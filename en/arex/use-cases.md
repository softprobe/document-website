---
title: Use cases and outcomes
---

# Use cases and outcomes

This page is for people evaluating Softprobe, writing a project proposal, or choosing where to start. It covers the jobs teams actually run, what you record and replay in each job, and production results reported from large rollouts. Customer names and system names are omitted.

Softprobe records real requests on a Java service, replays those requests against a new version in a test environment, and compares the results. The same loop covers migration checks, daily regression, pipeline gates, and AI-assisted analysis. How recording and replay work: [How it works](/en/arex/how-it-works).

## Pick a use case {#pick}

| Use case | When you use it | What you compare |
|----------|-----------------|------------------|
| [Database migration](#database) | You change the database, driver, or SQL dialect | Responses and dependency calls before and after the cutover |
| [Cloud platform migration](#cloud) | You move a service to another cloud, cluster, or runtime | Behavior on the old platform versus the new platform |
| [JDK migration](#jdk) | You move from one supported JDK to another | Behavior on the old JDK versus the new JDK |
| [Daily release regression](#daily) | You ship often and cannot rebuild every case by hand | Today's version versus recent production recordings |
| [CI/CD regression](#cicd) | The pipeline must stop a release when behavior changes | The new build versus production recordings |
| [AI coding agent](#ai-agent) | An agent should run the replay and explain the diffs | The same replay report a person would read |

Start with one service that already has production traffic. Attach the agent, collect recordings, then run the use case that matches the change in front of you.

## Database migration {#database}

Use this when the application stays the same and the database changes. Examples are a move from one relational database to another, a driver upgrade, or a SQL dialect change.

1. Attach the agent to the service on the current database. Record production or staging traffic. See [Attach the Java agent](/en/arex/java-agent) and [Recordings](/en/arex/recording).
2. Prepare a test instance of the same service against the new database. Keep the same application ID.
3. Choose what the replay should prove.
   - To check that application logic is unchanged, leave database calls mocked. The replay answers those calls from the recording. See [Replay settings](/en/arex/policies#replay).
   - To check the new database itself, let database calls reach the new database. Mock the other dependencies. Load the migrated data first. Keep this instance isolated from production.
4. Replay the recorded entry requests. Read the [replay report](/en/arex/replay-report). A difference in a response field, a SQL statement, or a row count is a migration defect until someone marks it as intended.

Replay does not migrate data. It checks that the service still behaves the same after the database change.

## Cloud platform migration {#cloud}

Use this when the service moves to another cloud, Kubernetes cluster, application server, or container image, and the request contract should stay the same.

1. Record on the current platform.
2. Deploy the same application version, or the migrated build, on the new platform. Attach the agent with the same application ID.
3. Replay recordings from the old platform against the new platform.
4. Treat unexpected differences as migration defects. Ignore only fields that change on every run, such as host names you have already reviewed. See [Diff rules](/en/arex/compare-rules-web-ui).

The test target must be the new platform, never production. See [Run and schedule replays](/en/arex/replay-and-diff).

## JDK migration {#jdk}

Use this when you move a service across supported Java versions. The agent supports JDK 8, 11, 17, and 21. JDK 17 and 21 need extra start-up flags. See [Supported frameworks](/en/arex/supported-frameworks) and [Attach the Java agent](/en/arex/java-agent#jdk17).

1. Record on the current JDK.
2. Start the same service on the target JDK in a test environment, with the agent attached.
3. Replay the recorded requests.
4. Review differences in responses, time handling, default charsets, and dependency calls. A JDK change often shows up as a field format change, not as a crash.

If the target JDK is outside the supported list, check compatibility before you plan the cutover.

## Daily release regression {#daily}

Use this when a service ships often and testers cannot rebuild every production case by hand.

1. Record production traffic continuously.
2. Pin rare but required requests, such as month-end jobs. See [Pinned cases](/en/arex/pinned-cases).
3. Create a scheduled replay that runs every day against the test environment. See [Scheduled replay](/en/arex/replay-and-diff#scheduled).
4. Developers and testers read the report and fix or accept each difference.

This is the everyday loop. Migration checks and pipeline gates reuse the same recordings.

## CI/CD regression {#cicd}

Use this when a release should not continue unless the replay result is clean.

1. After the pipeline deploys the new version to test, trigger a replay of production recordings. See [Replay after deployment](/en/arex/webhook-and-ci).
2. Continue the release only when the result is `CLEAN`. Stop for a behavior change, and also stop when the run tested nothing. See [CI/CD release regression](/en/arex/best-practices/release-regression).
3. Send the result to Feishu, DingTalk, or your own system. See [Replay notifications](/en/arex/notifications).

A worked example on a demo pricing service is in [CI/CD release regression](/en/arex/best-practices/release-regression). That page shows one release from commit to gate. It is a demo, not a customer production metric.

## AI coding agent {#ai-agent}

Use this when a coding agent should run Softprobe and explain a failed replay.

1. Give the agent the `sp` command line, or point it at [`/llms.txt`](/llms.txt). See [Choose how to integrate](/en/arex/agents/overview).
2. The agent starts a replay, reads the JSON result, and opens the diffs. See [Diagnose a failed replay](/en/arex/examples/agent-diagnose-replay).
3. A person still decides whether a difference is a defect or an intended change. The agent does not approve a release.

The console can also ask AI why a replay failed, after you connect a model and bind the code repository. See [Set up AI diagnosis](/en/arex/installation/ai-diagnosis).

## Production outcomes {#outcomes}

The figures below come from production use at large travel and financial organizations. They describe those rollouts. They are not a guarantee for a new deployment. Results depend on how many services record, how complete the recordings are, and whether replay can stop a release.

### Scale of one large rollout {#scale}

| Measure | Reported figure |
|---------|-----------------|
| Services | 5,000+ |
| APIs | 130,000+ |
| Replays per day | 400+ |
| Replay test cases | 110 million+ |
| Business coverage on onboarded flows | 100% of the flows those services actually recorded |
| Same-level code coverage | 90%+ |
| Online faults | About 60% fewer |

In that rollout, developers and testers handled replay findings themselves. The platform reported the differences. It did not own the production incident process.

### Reported efficiency and quality {#efficiency}

Teams in large travel and financial rollouts have reported:

| Measure | Reported change |
|---------|-----------------|
| Production incident rate | Down 75% |
| Delivery efficiency | Up 40% |
| Tester efficiency | 6 to 8 times the previous rate |

Use these figures as a reference for a feasibility study. For your own proposal, measure the same items on a pilot service: replay duration, cases replayed, differences found before release, tester hours spent on regression, and production defects after release.

## What to measure on a pilot {#pilot}

Record these numbers on one or two services before you write the full rollout plan.

| Question | What to record |
|----------|----------------|
| How long does regression take? | Time from deploy to replay result |
| How much manual case writing went away? | Cases replayed versus cases previously written by hand |
| Did quality improve? | Defects found by replay before release, and production defects after release |
| Did testers get time back? | Hours spent on regression before and after the pilot |
| Is the gate usable? | Share of releases that replay to `CLEAN` after ignore rules are set |

A pilot that records production traffic, replays it on every test deploy, and keeps the report is enough to replace a generic benefit claim with your own numbers.
