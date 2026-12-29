# DB·Hand 手记

[DB·Hand](https://github.com/ak47m165131) 的个人博客：关于学习、自由职业与日常思考的双语手记。

网站使用 [Astro](https://astro.build/) 构建为纯静态站点。视觉以 [webvs2/astro-art-template](https://github.com/webvs2/astro-art-template) 为起点，但模板中的产品落地页、演示文案和 Cloudflare 配置已全部移除，重新实现为个人博客。

- 中文站点：`/`
- 英文站点：`/en/`
- 在线站点：<https://dbhds.cc.cd/>（备用地址：<https://db-hand-blog.vercel.app/>）
- GitHub 仓库：<https://github.com/ak47m165131/db-hand-blog>

## 预览

![首页桌面预览](docs/screenshots/home-desktop.png)

<p>
  <img src="docs/screenshots/home-mobile.png" alt="首页手机预览" width="320">
  <img src="docs/screenshots/post-zh-desktop.png" alt="文章页预览" width="720">
</p>

## 功能

- 真正的中英双语：文案、日期、导航、RSS、页面元信息分别编写，语言切换会留在当前文章
- 文章系统：基于 Astro Content Collections 的 Markdown 文章
- 分类筛选：全部 / 思考 / 学习 / 工作 / 构建，纯客户端、无额外依赖
- 文章阅读体验：自动阅读时长、阅读进度条、标签、作者卡片、上一篇 / 下一篇
- 响应式布局：桌面、平板与手机；移动端胶囊导航折叠为菜单
- SEO：canonical、hreflang、Open Graph、Twitter Card、JSON-LD、站点地图、robots.txt
- RSS 订阅：`/rss.xml`（中文）与 `/en/rss.xml`（英文）
- 无障碍：跳转正文链接、键盘可操作菜单、可见焦点、语义化标签、`prefers-reduced-motion` 支持
- 零 UI 框架：全站样式为原生 CSS

## 页面

| 路径 | 页面 |
| --- | --- |
| `/`、`/en/` | 双语首页：个人介绍、最近文章、博客主张 |
| `/blog/`、`/en/blog/` | 文章列表与分类筛选 |
| `/blog/<slug>/`、`/en/blog/<slug>/` | 文章详情 |
| `/about/`、`/en/about/` | 关于我 |
| `/rss.xml`、`/en/rss.xml` | RSS 订阅 |
| `/sitemap-index.xml` | 站点地图 |
| `/robots.txt` | 爬虫规则 |

## 技术栈

- Astro 6（静态输出）
- `astro:content` + Markdown
- `@astrojs/sitemap`、`@astrojs/rss`
- 原生 CSS 与少量原生 JavaScript
- pnpm 11（含 `allowBuilds` 配置，确保 Vercel 上可执行 esbuild / sharp 的安装脚本）

## 本地运行

环境要求：Node.js >= 22.12（推荐 24），pnpm 11。

```bash
pnpm install
pnpm dev       # http://localhost:4321
pnpm build     # 输出到 dist/
pnpm preview   # 预览生产构建
```

## 写作

文章位于 `src/content/posts/zh/` 与 `src/content/posts/en/`。文件名决定 URL slug；两种语言用相同的文件名即可自动配对语言切换。

新增文章时，在两种语言目录里各放一个 Markdown 文件，例如 `zh/my-new-post.md` 与 `en/my-new-post.md`，frontmatter 如下：

```yaml
---
title: "文章标题"
description: "显示在列表页和摘要里的描述"
pubDate: 2026-12-30
lang: zh # en
category: notes # notes | learning | work | building
issue: "05" # 封面编号
coverTheme: coral # coral | ochre | sage | indigo
tags: ["标签一", "标签二"]
---
```

正文直接使用 Markdown。`h2`、`h3`、列表、引用、链接、行内代码和代码块都有对应样式。

## 部署到 Vercel

仓库已包含 `vercel.json` 与 `pnpm-lock.yaml`，导入仓库后无需手动填写构建命令：

- Framework Preset：Astro
- Install Command：`pnpm install --frozen-lockfile`
- Build Command：`pnpm build`
- Output Directory：`dist`
- Node.js：24.x（见 `.nvmrc`）

自定义域名为 `dbhds.cc.cd`（DNSHE 的 CNAME 记录 `@ → cname.vercel-dns.com`）。站点地址优先读取 Vercel 环境变量 `SITE_URL`，未设置时读取 `VERCEL_PROJECT_PRODUCTION_URL`，用于 canonical、RSS 与 sitemap。修改环境变量后需要重新部署。

## 目录结构

```text
.
├─ public/
│  ├─ images/db-hand-avatar.jpg    # GitHub 头像
│  ├─ images/og-default.png        # 1200×630 社交分享图
│  ├─ favicon.svg / icon-*.png
│  └─ site.webmanifest
├─ scripts/generate-assets.py      # 生成图标与 OG 图（可选）
├─ src/
│  ├─ components/                  # Header、Footer、PostCard、PostCover 等
│  ├─ content/posts/zh|en/         # Markdown 文章
│  ├─ data/site.ts                 # 站点信息、路由、分类、界面文案
│  ├─ layouts/BaseLayout.astro
│  ├─ lib/posts.ts                 # 文章查询、阅读时长、日期格式
│  ├─ pages/                       # 中英文路由、RSS、robots、404
│  ├─ styles/global.css            # 整站样式与响应式
│  ├─ views/                       # 首页、列表、关于、文章页视图
│  └─ content.config.ts
├─ astro.config.mjs
├─ vercel.json
└─ package.json
```

## 关于内容

- 个人资料（名称 `DB·Hand`、账号 `ak47m165131`、`Freelancing`、`Japan / Singapore`、简介）来自其公开 GitHub 资料。
- 头像来自其 GitHub 公开头像。
- 当前 4 篇文章（中英文各 4 篇）是围绕上述资料写下的开篇文字。**这些开篇文字由 AI 助手起草、翻译并排版，属于起始内容，不等同于本人已定稿的个人经历。** 建议在公开分享前阅读、修改，替换为真正属于自己的表达。`how-this-blog-was-built` 一文中也对此做了说明。
- 模板原有的“智能科技 / 产品 / 价值 / 故事”演示内容、Unsplash 人像和 Cloudflare 配置均已删除。

## 设计来源与许可

- 视觉起点：[webvs2/astro-art-template](https://github.com/webvs2/astro-art-template)（README 标注 MIT）。保留其胶囊导航、暖白底色、黑白对比、斜体衬线强调与柔和珊瑚色光晕的设计语言，页面结构、组件、样式、内容与部署配置均重新编写。
- 代码许可：见 [LICENSE](./LICENSE)（MIT）。
- 文章与个人标识：版权归 DB·Hand 所有；除代码许可范围外，未经许可请勿转载文章内容。
