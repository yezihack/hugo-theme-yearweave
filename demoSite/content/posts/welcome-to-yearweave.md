---
title: "YearWeave 主题介绍：岁月有序，文字无界"
date: 2026-12-16T10:00:00+08:00
categories: ["Guide"]
tags: ["YearWeave", "Hugo", "Theme"]
series: "YearWeave Guide"
description: "认识 YearWeave（年织）Hugo 主题的设计理念、三栏编辑部布局与核心阅读体验。"
---

欢迎来到 **YearWeave（年织）** 在线演示站。这是一款专为长期技术笔记、工程复盘与个人知识归档打造的极简 Hugo 主题。

## 为什么做 YearWeave

很多博客主题在文章只有十几篇时很好看，一旦写满三年、积累上百篇记录，就会变得难以回溯。YearWeave 从一开始就围绕**多年跨度的高密度内容**来设计：

- 首页采用清晰的 **10 篇 5×2 双列网格分页**，阅读节奏工整，不因单篇特写或跨年折叠破坏布局平衡。
- 归档页 `/posts/` 将全部文章按年份编织成可折叠的编年时间线，配合顶部年度写作热力图与右侧年份跳转轨，一秒直达任意年份。
- 全站零重型前端框架、零外部 CDN 依赖，字体、KaTeX 公式与全文检索全部本地打包。

## 页面导览

你可以在这个演示站里直接体验所有交互能力：

1. **右侧年份跳转**：点击 `2025` 或 `2024`，首页将自动跳转至归档页并展开对应年份。
2. **即时全文搜索**：按下 `Ctrl+K`（macOS 为 `Cmd+K`）或点击左侧 **Search Articles**，输入 `KaTeX`、`GitHub` 或 `Hugo` 实时检索。
3. **随机漫游**：点击左侧 **Random Article**，从全站文章中随机挑选一篇开启阅读。
4. **3D 标签球与分类索引**：访问 **Tags** 与 **Categories** 页面体验多维内容导航。
5. **明暗切换**：点击左下角太阳/月亮按钮，在深黑曜石与暖纸浅色间平滑切换。

## 三步快速开始

```bash
hugo new site my-blog && cd my-blog
git init
git submodule add https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave
cp themes/hugo-theme-yearweave/exampleSite/hugo.toml ./hugo.toml
hugo server -D
```

更多配置细节请继续阅读本系列的后续文章。
