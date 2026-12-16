# YearWeave（年织）

[![License: MIT](https://img.shields.io/badge/License-MIT-F2B83E.svg)](./LICENSE)
[![Hugo](https://img.shields.io/badge/Hugo-0.101.0+-179BD7?style=flat&logo=hugo)](https://gohugo.io)

**[English](./README.md) | [简体中文](./README.cn.md)**

> 一款克制、耐读的开源 Hugo 博客主题，专为长期写作、年份归档与极简编辑部叙事而设计。
>
> 岁月有序，文字无界。

![YearWeave 主题截图](./images/screenshot.png)

## 特性一览

- **年份展厅归档** — 按年份组织文章，支持折叠展开、最新文章特写卡与右栏一键年份跳转。
- **三栏均衡版式** — 固定极简侧栏 + 宽裕正文阅读区 + 场景化右栏（年份跳转 / 分类统计 / 热门标签 / 实时滚动高亮目录）。
- **深色黑曜石 / 暖纸浅色双主题** — 支持 45° 对角扫描 View Transitions 切换动效。
- **写作贡献热力图** — 支持「最近 12 个月」与按年份切换的日历热力图。
- **分类特写索引 & 3D 标签地球** — 点击分类弹出特写卡片，标签页支持可拖拽 3D 球面云。
- **本地全文检索与随机漫游** — 基于 Fuse.js 的离线搜索（`Ctrl+K` / `/` 快捷键 + 搜索历史）与随机文章发现。
- **技术写作开箱即用** — 本地 KaTeX 数学公式、代码块一键复制、标签页、Mermaid / PlantUML 图表，以及 YouTube / Bilibili 响应式视频嵌入。
- **全端响应式** — 桌面端、窄屏与 390px 手机端零横向溢出，移动端提供独立目录抽屉。

## 快速开始

### 1. 安装主题

```bash
# 推荐：作为 Git 子模块添加
git submodule add https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave

# 或直接克隆
git clone https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave
```

### 2. 配置站点

复制示例配置：

```bash
cp themes/hugo-theme-yearweave/exampleSite/hugo.toml ./
```

按需修改 `hugo.toml`：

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

### 3. 创建文章并本地预览

```bash
hugo new posts/hello-world.md
hugo new about/_index.md
hugo server
```

访问 `http://localhost:1313` 即可预览。

## 写作与常用功能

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

本项目基于 [MIT License](./LICENSE) 开源。

## 致谢

- 致敬 [Poison](https://github.com/lukeorth/poison)（Luke Orth）与 [Hyde](https://github.com/mdo/hyde)（Mark Otto）。
- 维护者：[yezihack](https://github.com/yezihack)。
