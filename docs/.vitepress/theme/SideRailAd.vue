<script setup>
import { computed, onMounted } from 'vue'
import { useData } from 'vitepress'

// 넓은 화면(1600px 이상)에서만, 본문 오른쪽(목차 칼럼 바깥) 여백에 뜨는 세로 광고 한 개.
// VitePress 레이아웃은 왼쪽 정렬이라 화면이 넓어져도 남는 공간은 항상 오른쪽에 생긴다.
// config.mjs의 themeConfig.adsense.slots.sideRail 에 슬롯 ID를 넣으면 활성화됩니다.
const { theme } = useData()
const adsense = computed(() => theme.value.adsense || {})
const slotId = computed(() => (adsense.value.slots || {}).sideRail || '')
const enabled = computed(() => !!(adsense.value.enabled && adsense.value.client && slotId.value))

onMounted(() => {
  if (!enabled.value) return
  try {
    ;(window.adsbygoogle = window.adsbygoogle || []).push({})
  } catch (e) {
    // 애드블록/개발 환경 등에서는 조용히 무시
  }
})
</script>

<template>
  <ins
    v-if="enabled"
    class="adsbygoogle side-rail"
    style="display:inline-block;width:160px;height:600px"
    :data-ad-client="adsense.client"
    :data-ad-slot="slotId"
  ></ins>
  <div v-else class="side-rail side-rail--placeholder">광고</div>
</template>

<style scoped>
.side-rail {
  position: fixed;
  top: 120px;
  right: 12px;
  width: 160px;
  height: 600px;
  z-index: 10;
  display: none;
}
.side-rail--placeholder {
  align-items: center;
  justify-content: center;
  color: var(--vp-c-text-3);
  font-size: 0.8rem;
  border: 1px dashed var(--vp-c-divider);
  border-radius: 8px;
  background: var(--vp-c-bg-soft);
}
/* 사이드바(약 272px) + 본문 + outline(약 224px)이 다 펼쳐지고도
   왼쪽에 광고 자리가 남는 아주 넓은 화면에서만 보여준다 */
@media (min-width: 1600px) {
  .side-rail { display: flex; }
}
</style>
