<script setup>
import { useData } from 'vitepress'
const { frontmatter } = useData()
</script>

<template>
  <div v-if="frontmatter.chapterNum || frontmatter.appendixLetter">
    <div class="chapter-hero">
      <div class="chapter-hero-badge">
        <span v-if="frontmatter.chapterNum">{{ frontmatter.chapterNum }}장</span>
        <span v-else>부록 {{ frontmatter.appendixLetter }}</span>
      </div>
      <h1 class="chapter-hero-title">{{ frontmatter.title }}</h1>
      <div v-if="frontmatter.partLabel" class="chapter-hero-part">{{ frontmatter.partLabel }}</div>
    </div>
    <AdSlot name="chapterTop" label="장 상단 광고" />
  </div>
</template>

<style scoped>
.chapter-hero {
  margin: 0 0 2rem 0;
  padding: 1.5rem 1.75rem;
  border-radius: 12px;
  background: linear-gradient(135deg, var(--vp-c-brand-soft), transparent);
  border: 1px solid var(--vp-c-divider);
}
.chapter-hero-badge {
  display: inline-block;
  font-size: 0.8rem;
  font-weight: 700;
  letter-spacing: 0.02em;
  color: var(--vp-c-brand-1);
  background: var(--vp-c-bg);
  border: 1px solid var(--vp-c-brand-1);
  border-radius: 999px;
  padding: 0.15rem 0.7rem;
  margin-bottom: 0.6rem;
}
.chapter-hero-title {
  font-size: 1.6rem;
  line-height: 1.35;
  margin: 0.2rem 0 0.4rem 0;
  border-top: none !important;
  padding-top: 0 !important;
}
.chapter-hero-part {
  font-size: 0.85rem;
  color: var(--vp-c-text-2);
}
@media (max-width: 640px) {
  .chapter-hero { padding: 1.1rem 1.1rem; }
  .chapter-hero-title { font-size: 1.25rem; }
}
</style>
