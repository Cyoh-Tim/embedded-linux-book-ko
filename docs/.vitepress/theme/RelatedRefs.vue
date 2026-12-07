<script setup>
import { useData } from 'vitepress'
const { frontmatter } = useData()
</script>

<template>
  <div v-if="frontmatter.related && frontmatter.related.length" class="related-refs">
    <div class="related-refs-label">이어지는 내용 — 같이 보면 좋은 곳</div>
    <div class="related-refs-list">
      <a
        v-for="r in frontmatter.related"
        :key="r.link"
        :href="r.link"
        class="related-refs-chip"
      >
        <span class="related-refs-chip-num">{{ r.label }}</span>
        <span class="related-refs-chip-title">{{ r.title }}</span>
      </a>
    </div>
  </div>
</template>

<style scoped>
.related-refs {
  margin: 0 0 2rem 0;
  padding: 0.9rem 1.1rem;
  border-radius: 10px;
  border: 1px dashed var(--vp-c-divider);
  background: var(--vp-c-bg-soft);
}
.related-refs-label {
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--vp-c-text-2);
  margin-bottom: 0.5rem;
}
.related-refs-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
}
.related-refs-chip {
  display: inline-flex;
  align-items: baseline;
  gap: 0.4rem;
  padding: 0.3rem 0.65rem;
  border-radius: 8px;
  background: var(--vp-c-bg);
  border: 1px solid var(--vp-c-divider);
  text-decoration: none !important;
  font-size: 0.85rem;
  transition: border-color 0.15s;
}
.related-refs-chip:hover {
  border-color: var(--vp-c-brand-1);
}
.related-refs-chip-num {
  font-weight: 700;
  color: var(--vp-c-brand-1);
  white-space: nowrap;
}
.related-refs-chip-title {
  color: var(--vp-c-text-1);
}
</style>
