<script setup>
import { computed, onMounted } from 'vue'
import { useData } from 'vitepress'

// name: config.mjs의 themeConfig.adsense.slots 안에 있는 키 이름
//       (예: 'chapterTop', 'chapterBottom', 'home', 'toc')
const props = defineProps({
  name: { type: String, required: true },
  label: { type: String, default: '광고' },
})

const { theme } = useData()
const adsense = computed(() => theme.value.adsense || {})
const slotId = computed(() => (adsense.value.slots || {})[props.name] || '')
const enabled = computed(() => !!(adsense.value.enabled && adsense.value.client && slotId.value))

function loadAdsenseScript(client) {
  if (document.querySelector('script[data-adsbygoogle-loader]')) return
  const s = document.createElement('script')
  s.async = true
  s.src = `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${client}`
  s.crossOrigin = 'anonymous'
  s.setAttribute('data-adsbygoogle-loader', '1')
  document.head.appendChild(s)
}

onMounted(() => {
  if (!enabled.value) return
  loadAdsenseScript(adsense.value.client)
  try {
    ;(window.adsbygoogle = window.adsbygoogle || []).push({})
  } catch (e) {
    // 애드블록/개발 환경 등에서는 조용히 무시
  }
})
</script>

<template>
  <div class="ad-slot">
    <ins
      v-if="enabled"
      class="adsbygoogle"
      style="display:block"
      :data-ad-client="adsense.client"
      :data-ad-slot="slotId"
      data-ad-format="auto"
      data-full-width-responsive="true"
    ></ins>
    <div v-else class="ad-slot__placeholder">{{ label }} 자리 — config.mjs에서 애드센스를 켜면 여기에 표시됩니다</div>
  </div>
</template>

<style scoped>
.ad-slot {
  margin: 1.25rem 0;
}
.ad-slot__placeholder {
  min-height: 90px;
  border: 1px dashed var(--vp-c-divider);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  color: var(--vp-c-text-3);
  font-size: 0.78rem;
  padding: 0.5rem 1rem;
  background: var(--vp-c-bg-soft);
}
</style>
