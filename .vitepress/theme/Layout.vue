<script setup lang="ts">
import DefaultTheme from 'vitepress/theme'
import SpFooter from './components/SpFooter.vue'
import PlatformScopeNote from './components/PlatformScopeNote.vue'
import { computed } from 'vue'
import { useData } from 'vitepress'
import { isProductPath } from '../../auth/policy'
const { page } = useData()
const isBlackboxGuide = computed(() => /^(en|zh)\/(blackbox|ui-testing)\//.test(page.value.relativePath))
const isChinese = computed(() => page.value.relativePath.startsWith('zh/'))
</script>

<template>
  <DefaultTheme.Layout :class="{ 'public-doc-page': !isProductPath('/' + page.relativePath) }">
    <template #doc-before>
      <PlatformScopeNote />
      <div v-if="isBlackboxGuide" class="custom-block info sp-scope-note">
        <p v-if="isChinese">新的托管云生产端点将在切换后启用。使用 Staging 或自托管环境时，请选择<a href="/zh/blackbox/configuration#managed-cloud-endpoints">你的工作区对应的端点</a>。</p>
        <p v-else>The new Managed Cloud production endpoints become available at cutover. For staging or self-hosted setups, use <a href="/en/blackbox/configuration#managed-cloud-endpoints">the endpoint for your workspace</a>.</p>
      </div>
    </template>
    <template #layout-bottom>
      <form v-if="isProductPath('/' + page.relativePath)" class="docs-logout" action="/__docs/logout" method="post">
        <button type="submit">{{ page.relativePath.startsWith('zh/') ? '退出文档访问' : 'Sign out of documentation' }}</button>
      </form>
      <SpFooter />
    </template>
  </DefaultTheme.Layout>
</template>

<style>
.public-doc-page .VPNavBarSearch { display: none; }
.docs-logout { text-align: center; padding: 16px; font-size: 13px; color: var(--vp-c-text-2); }
.docs-logout button:hover { color: var(--vp-c-brand-1); }
</style>
