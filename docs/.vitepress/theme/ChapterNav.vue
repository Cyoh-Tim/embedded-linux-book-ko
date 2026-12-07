<script setup>
import { useData } from 'vitepress'
const { frontmatter } = useData()
</script>

<template>
  <div v-if="frontmatter.chapterNum || frontmatter.appendixLetter">
    <AdSlot name="chapterBottom" label="장 하단 광고" />
    <div
      v-if="frontmatter.prevLink || frontmatter.nextLink"
      class="chapter-nav"
    >
      <a v-if="frontmatter.prevLink" :href="frontmatter.prevLink" class="chapter-nav-card prev">
        <div class="chapter-nav-dir">← 이전</div>
        <div class="chapter-nav-title">{{ frontmatter.prevTitle }}</div>
      </a>
      <a v-if="frontmatter.nextLink" :href="frontmatter.nextLink" class="chapter-nav-card next">
        <div class="chapter-nav-dir">다음 장 →</div>
        <div class="chapter-nav-title">{{ frontmatter.nextTitle }}</div>
      </a>
    </div>
  </div>
</template>

<style scoped>
.chapter-nav {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
  margin-top: 3rem;
  padding-top: 1.5rem;
  border-top: 1px solid var(--vp-c-divider);
}
.chapter-nav-card {
  display: block;
  padding: 1rem 1.2rem;
  border-radius: 10px;
  border: 1px solid var(--vp-c-divider);
  text-decoration: none !important;
  transition: border-color 0.15s, background 0.15s;
}
.chapter-nav-card:hover {
  border-color: var(--vp-c-brand-1);
  background: var(--vp-c-bg-soft);
}
.chapter-nav-card.next {
  text-align: right;
  grid-column: 2;
}
.chapter-nav-card.prev {
  grid-column: 1;
}
.chapter-nav-dir {
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--vp-c-text-2);
  margin-bottom: 0.3rem;
}
.chapter-nav-title {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--vp-c-brand-1);
}
@media (max-width: 640px) {
  .chapter-nav { grid-template-columns: 1fr; }
  .chapter-nav-card.next { grid-column: 1; text-align: left; }
}
</style>
