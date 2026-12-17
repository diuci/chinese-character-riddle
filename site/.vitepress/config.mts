import { defineConfig } from 'vitepress'

// 内容仓浏览站：直接浏览 markdown 字谜库。
// 部署到 GitHub Pages 项目页（base /<repo>/）；不绑自定义域（分站才是 zimi.diuci.com）。
const base = process.env.SITE_BASE || '/chinese-character-riddle/'

export default defineConfig({
  base,
  lang: 'zh-CN',
  title: '字谜库',
  titleTemplate: ':title | 字谜库',
  description: '按谜种、难度与标签整理的 500 篇字谜 + 100 条原创灯谜。古典公版原文，自撰注释解析 CC BY 4.0，逐篇标注来源与许可。',

  themeConfig: {
    nav: [
      { text: '总览', link: '/' },
      { text: '索引', link: '/riddles/索引' },
      { text: '打印版', link: '/print' },
      { text: '数据来源', link: '/sources' },
      { text: '指南', link: '/guide' },
    ],

    // 侧栏按目录结构自动生成：riddles/<谜种>/<谜面>
    sidebar: 'auto',

    search: {
      provider: 'local',
      options: {
        detailedView: true,
        miniSearch: {
          searchOptions: {
            fuzzy: 0.2,
            prefix: true,
            boost: { title: 4, answer: 3 },
          },
        },
      },
    },

    outline: { level: [2, 3], label: '本页目录' },

    socialLinks: [
      { icon: 'github', link: 'https://github.com/diuci/chinese-character-riddle' },
    ],

    footer: {
      message: '古典谜面/谜底/古籍解析属公有领域（97 篇）；我方原创当代谜、灯谜、注释、解析与编排（403 字谜 + 100 灯谜）采用 CC BY 4.0。',
      copyright: '内容来源与授权说明见「数据来源」。',
    },

    lastUpdated: true,
    docFooter: { prev: '上一篇', next: '下一篇' },
  },
})
