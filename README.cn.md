# YearWeave（年织）

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-F2B83E.svg)](https://github.com/yezihack/hugo-theme-yearweave/blob/main/LICENSE)
[![Hugo](https://img.shields.io/badge/Hugo-0.101.0+-179BD7?style=flat&logo=hugo)](https://gohugo.io)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-222222?style=flat&logo=github)](https://yezihack.github.io/hugo-theme-yearweave/)

**[English](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.md) | [简体中文](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.cn.md) | [日本語](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.ja.md)** | **[在线演示](https://yezihack.github.io/hugo-theme-yearweave/)**

> 一款克制、耐读的开源 Hugo 博客主题，专为长期写作、年份归档与极简编辑部叙事而设计。
>
> 岁月有序，文字无界。

![YearWeave 主题截图](https://raw.githubusercontent.com/yezihack/hugo-theme-yearweave/main/images/screenshot.png)

## 特性一览

- **年份展厅归档** — 按年份组织文章，支持折叠展开、最新文章特写卡与右栏一键年份跳转。
- **三栏均衡版式** — 固定极简侧栏 + 宽裕正文阅读区 + 场景化右栏（年份跳转 / 分类统计 / 热门标签 / 实时滚动高亮目录）。
- **深色黑曜石 / 暖纸浅色双主题** — 支持 45° 对角扫描 View Transitions 切换动效。
- **写作贡献热力图** — 支持「最近 12 个月」与按年份切换的日历热力图。
- **分类特写索引 & 3D 标签地球** — 点击分类弹出特写卡片，标签页支持可拖拽 3D 球面云。
- **本地全文检索与随机漫游** — 基于 Fuse.js 的离线搜索（`Ctrl+K` / `/` 快捷键 + 搜索历史）与随机文章发现。
- **技术写作开箱即用** — 本地 KaTeX 数学公式、代码块一键复制、标签页、Mermaid / PlantUML 图表，以及 YouTube / Bilibili 响应式视频嵌入。
- **全端响应式** — 桌面端、窄屏与 390px 手机端零横向溢出，移动端提供独立目录抽屉。

## 与原版 Poison 的核心差异

YearWeave 衍生自 [Poison](https://github.com/lukeorth/poison)（GPL-3.0），面向多年跨度、高密度技术博客进行了深度重构：

- **重构三栏编辑部布局**：在原版双栏基础上重构为固定左栏 + 宽裕居中阅读区 + 场景化吸顶右栏（年份跳转 / 分类统计 / 标签云 / 实时滚动高亮 TOC）。
- **首页分页展厅与编年归档分离**：首页采用规整的 5×2（每页 10 篇）双列展厅与窗口化分页；`/posts/` 提供最新文章特写卡、按年折叠时间线与跨页年份锚点定位（`/posts/#posts-YYYY`）。
- **原生年度写作热力图**：零外部图表库依赖，支持「最近 12 个月」与任意年份切换。
- **离线检索与多维发现页**：新增基于 Fuse.js + `index.json` 的本地全文检索（`Ctrl+K` / `/` 与搜索历史）、随机文章漫游、聚焦抽屉分类索引与可拖拽 3D 标签球。
- **编辑部视觉与子路径兼容**：全新黑曜石深色 / 暖纸浅色色板与 45° View Transitions 切换、侧栏交互零位移、`params.socials` 17 种内置矢量图标、移动端目录抽屉、YouTube/Bilibili 响应式短代码，以及完整的 GitHub Pages 项目子路径兼容。

## 快速开始

### 1. 安装 Hugo 与 Git

YearWeave 需要 **Hugo >= 0.101.0**（推荐 Extended 扩展版）与 **Git**。

```bash
# macOS（Homebrew）
brew install hugo

# Windows（Winget）
winget install Hugo.Hugo.Extended

# Windows（Scoop）
scoop install hugo-extended

# Linux（Ubuntu / Debian）
sudo apt update && sudo apt install -y hugo git
```

> 也可以直接前往 [Hugo Releases](https://github.com/gohugoio/hugo/releases) 下载对应系统的最新 Extended 二进制包。

安装完成后检查版本：

```bash
hugo version
```

### 2. 创建本地博客站点

```bash
hugo new site my-blog
cd my-blog
git init
```

### 3. 安装 YearWeave 主题

```bash
# 推荐：作为 Git 子模块添加
git submodule add https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave

# 或直接克隆
git clone https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave
```

### 4. 配置 `hugo.toml`

复制示例配置到博客根目录：

```bash
cp themes/hugo-theme-yearweave/exampleSite/hugo.toml ./hugo.toml
```

编辑 `hugo.toml`，确保 `theme = "hugo-theme-yearweave"` 并按需修改站点信息：

```toml
baseURL = 'https://your-domain.com/'
title = "YearWeave"
theme = "hugo-theme-yearweave"

[Author]
    name = "你的名字"

[params]
    brand = "YearWeave"
    brand_image = "/images/logo-mark.png"
    favicon = "/images/favicon.png"
    description = "Timeless writing, thoughtful archives. 岁月有序，文字无界。"
    dark_mode = true
    heatmap_enable = true

    menu = [
        {Name = "Home", URL = "/"},
        {Name = "Posts", URL = "/posts/"},
        {Name = "Categories", URL = "/categories/"},
        {Name = "Tags", URL = "/tags/"},
        {Name = "About", URL = "/about/"}
    ]

    # 侧边栏社交链接（推荐数组写法；也兼容 github_url / x_url / email_url 等扁平写法）
    socials = [
        { name = "GitHub", icon = "github", url = "https://github.com/your-name" },
        { name = "X", icon = "x", url = "https://x.com/your-handle" },
        { name = "Email", icon = "email", url = "mailto:you@example.com" }
    ]
    rss_icon = true
```

内置支持的社交图标：`github`、`x`、`twitter`、`bilibili`、`youtube`、`telegram`、`discord`、`linkedin`、`gitlab`、`mastodon`、`bluesky`、`weibo`、`zhihu`、`instagram`、`facebook`、`matrix`、`email`（其他自定义名称自动回退为地球链接图标）。同样支持扁平参数写法（如 `github_url`、`x_url`、`bilibili_url`、`email_url` 等）。

### 5. 创建文章并本地预览

```bash
# 创建第一篇文章
hugo new posts/hello-world.md

# 创建关于页面
hugo new about/_index.md

# 启动本地开发服务器（-D 同时预览草稿）
hugo server -D
```

浏览器访问 `http://localhost:1313` 即可实时预览。正式发布文章时将 front matter 中的 `draft` 设为 `false`，运行 `hugo --minify` 生成 `public/` 静态文件用于部署。

## 写作与常用功能

### Front Matter 示例

```yaml
---
title: "文章标题"
date: 2026-01-15
description: "简短摘要"
tags: ["hugo", "写作"]
categories: ["随笔"]
draft: false
---
```

### 插入视频

在文章正文任意位置插入 YouTube 或 Bilibili 视频：

```markdown
{{< youtube "https://www.youtube.com/watch?v=aqz-KE-bpKQ" >}}
{{< bilibili "https://www.bilibili.com/video/BV1xx411c7mD" >}}

<!-- 也可以直接传视频 ID -->
{{< youtube gXT0iZQCYUw >}}
{{< bilibili BV1gj1WzUEVG >}}
```

### 本地搜索页

创建 `content/search/_index.md`：

```yaml
---
title: "Search"
slug: "search"
outputs:
  - html
---
```

并确保 `hugo.toml` 中首页输出包含 JSON：`home = ["HTML", "RSS", "JSON"]`。

## 本地自测门禁

运行完整的 L1–L3 自动化验证（模板检查 + JS 语法检查 + 零警告 Hugo 构建 + 桌面/移动端 Playwright E2E 实测）：

```powershell
./scripts/check.ps1
```

## 开源协议

本项目基于 [GNU General Public License v3.0 (GPL-3.0)](https://github.com/yezihack/hugo-theme-yearweave/blob/main/LICENSE) 开源，与上游 [Poison](https://github.com/lukeorth/poison) 主题保持许可证兼容。

## 致谢

- 致敬 [Poison](https://github.com/lukeorth/poison)（Luke Orth）与 [Hyde](https://github.com/mdo/hyde)（Mark Otto）。
- 维护者：[yezihack](https://github.com/yezihack)。
