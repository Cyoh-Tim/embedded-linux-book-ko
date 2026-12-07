import DefaultTheme from 'vitepress/theme'
import { h } from 'vue'
import ChapterHero from './ChapterHero.vue'
import RelatedRefs from './RelatedRefs.vue'
import ChapterNav from './ChapterNav.vue'
import AdSlot from './AdSlot.vue'
import SideRailAd from './SideRailAd.vue'
import './custom.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    // AdSlot을 전역 등록해서 index.md/toc.md 같은 마크다운 파일 안에서도
    // import 없이 <AdSlot name="..." /> 형태로 바로 쓸 수 있게 한다.
    app.component('AdSlot', AdSlot)
  },
  Layout() {
    return h(DefaultTheme.Layout, null, {
      'doc-before': () => [h(ChapterHero), h(RelatedRefs)],
      'doc-after': () => h(ChapterNav),
      'layout-top': () => h(SideRailAd),
    })
  },
}
