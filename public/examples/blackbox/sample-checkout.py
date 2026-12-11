"""Send one synthetic checkout failure to a local Blackbox instance."""

import json
from time import time_ns
from urllib.error import URLError
from urllib.request import Request, urlopen
from uuid import uuid4


def attributes(values):
    return [
        {"key": key, "value": {"intValue" if isinstance(value, int) else "stringValue": value}}
        for key, value in values.items()
    ]


def main():
    trace_id = uuid4().hex
    session_id = str(uuid4())
    checkout_id, dependency_id, payment_id = (uuid4().hex[:16] for _ in range(3))
    now = time_ns() - 50_000_000
    payment_error = '{"error":"processor_unavailable"}'
    operations = [
        ("checkout", "/checkout", 2, checkout_id, None, 502, '{"error":"payment_failed"}', 0, 40),
        ("checkout", "/authorize", 3, dependency_id, checkout_id, 503, payment_error, 5, 35),
        ("payments", "/authorize", 2, payment_id, dependency_id, 503, payment_error, 10, 30),
    ]
    resources = []
    for service, path, kind, span_id, parent_id, status, body, started, ended in operations:
        span = {
            "traceId": trace_id,
            "spanId": span_id,
            "name": f"POST {path}",
            "kind": kind,
            "startTimeUnixNano": str(now + started * 1_000_000),
            "endTimeUnixNano": str(now + ended * 1_000_000),
            "status": {"code": 2},
            "attributes": attributes({
                "session.id": session_id,
                "http.request.method": "POST",
                "url.path": path,
                "http.response.status_code": status,
                "http.response.body": body,
            }),
        }
        if parent_id:
            span["parentSpanId"] = parent_id
        resources.append({
            "resource": {"attributes": attributes({"service.name": service})},
            "scopeSpans": [{"spans": [span]}],
        })

    request = Request(
        "http://127.0.0.1:4318/v1/traces",
        data=json.dumps({"resourceSpans": resources}).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=5) as response:
            rejected = json.load(response).get("partialSuccess", {}).get("rejectedSpans", 0)
    except URLError as error:
        raise SystemExit(f"Could not send the sample. Check that blackbox up is running. {error}") from error
    if int(rejected):
        raise SystemExit(f"Blackbox rejected {rejected} sample spans.")
    print(f"Trace ID: {trace_id}")
    print(f"Explorer: http://127.0.0.1:8090/?trace={trace_id}&span={payment_id}")


if __name__ == "__main__":
    main()
