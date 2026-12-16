# YearWeave

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-F2B83E.svg)](https://github.com/yezihack/hugo-theme-yearweave/blob/main/LICENSE)
[![Hugo](https://img.shields.io/badge/Hugo-0.101.0+-179BD7?style=flat&logo=hugo)](https://gohugo.io)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-222222?style=flat&logo=github)](https://yezihack.github.io/hugo-theme-yearweave/)

**[English](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.md) | [简体中文](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.cn.md) | [日本語](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.ja.md)** | **[Live Demo](https://yezihack.github.io/hugo-theme-yearweave/)**

> A refined Hugo theme for timeless writing, thoughtful archives, and minimalist editorial storytelling.
>
> 岁月有序，文字无界。

![YearWeave Theme Screenshot](https://raw.githubusercontent.com/yezihack/hugo-theme-yearweave/main/images/screenshot.png)

## Features

- **Editorial Gallery Archive** — Posts grouped chronologically by year with collapsible sections, featured latest essay card, and instant right-rail year jumping.
- **Three-Column Balanced Layout** — Fixed minimal sidebar, generous reading column, and context-aware right rail (archive years, category counts, hot tags, or live scrollspy TOC).
- **Dark & Warm Paper-Light Modes** — Deep obsidian dark palette and cream editorial light palette with View Transitions diagonal sweep animation.
- **Contribution Heatmap** — Interactive GitHub-style writing heatmap with selectable rolling 12-month and per-year views.
- **Interactive Category Index & 3D Tag Globe** — Focused category preview drawer and draggable Fibonacci-sphere tag visualization.
- **Instant Local Search & Random Discovery** — Fuse.js full-text search (`Ctrl+K` / `/`) with search history, plus one-click random post navigation.
- **Technical Writing Ready** — Self-hosted KaTeX math formulas, code blocks with copy button, tabbed content, Mermaid/PlantUML diagrams, and responsive YouTube / Bilibili video embeds.
- **Responsive & Accessible** — Clean single-row mobile header navigation, mobile TOC drawer, and zero horizontal overflow.

## Why YearWeave (Differences from Poison)

YearWeave started from [Poison](https://github.com/lukeorth/poison) (GPL-3.0) and has been substantially redesigned for multi-year, high-volume technical archives:

- **Completely Redesigned Three-Column Editorial Layout** — Replaces Poison's two-column layout with a fixed minimal sidebar, a wide centered reading column, and a context-aware sticky right rail (archive year-jump on list pages, category counts on `/categories/`, tag cloud on `/tags/`, and live scrollspy TOC on articles).
- **Split Gallery Homepage & Chronological Archive** — Homepage uses a balanced 5×2 (10 cards per page) gallery grid with windowed pagination, while `/posts/` offers a dedicated Chronicle Archive with a featured latest essay card, collapsible year sections, and cross-page year jumping (`/posts/#posts-YYYY`).
- **Built-in Annual Writing Heatmap** — Native JS GitHub-style contribution calendar with rolling 12-month and per-year selector, with zero external chart libraries.
- **Interactive Discovery Pages** — Adds a full-text offline search page (`Ctrl+K` / `/`) powered by Fuse.js + `index.json` with search history, a one-click Random Article button, a focus-drawer Category Index (`/categories/`), and an interactive draggable 3D Fibonacci Tag Globe (`/tags/`).
- **Refined Visual System & Motion** — Introduces an editorial obsidian-dark & warm paper-light palette with View Transitions 45° diagonal sweep, zero-shift sidebar controls, flexible `params.socials` with 17 built-in SVG icons, mobile TOC drawer, YouTube/Bilibili shortcodes, and full GitHub Pages subpath compatibility (no `<base href>`).

## Quick Start

### 1. Install Hugo & Git

YearWeave requires **Hugo >= 0.101.0** (Extended edition recommended) and **Git**.

```bash
# macOS (Homebrew)
brew install hugo

# Windows (Winget)
winget install Hugo.Hugo.Extended

# Windows (Scoop)
scoop install hugo-extended

# Linux (Ubuntu / Debian)
sudo apt update && sudo apt install -y hugo git
```

> Or download the latest prebuilt binary directly from [Hugo Releases](https://github.com/gohugoio/hugo/releases).

Verify the installation:

```bash
hugo version
```

### 2. Create a Local Blog Site

```bash
hugo new site my-blog
cd my-blog
git init
```

### 3. Install YearWeave Theme

```bash
# Add as a Git submodule (recommended)
git submodule add https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave

# Or clone directly
git clone https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave
```

### 4. Configure `hugo.toml`

Copy the example configuration (and optionally default logo/favicon assets):

```bash
cp themes/hugo-theme-yearweave/exampleSite/hugo.toml ./hugo.toml
```

Edit `hugo.toml` and set `theme = "hugo-theme-yearweave"`:

```toml
baseURL = 'https://your-domain.com/'
title = "YearWeave"
theme = "hugo-theme-yearweave"

[Author]
    name = "Your Name"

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

    # Social links (ordered list; flat keys like github_url / x_url / email_url are also supported)
    socials = [
        { name = "GitHub", icon = "github", url = "https://github.com/your-name" },
        { name = "X", icon = "x", url = "https://x.com/your-handle" },
        { name = "Email", icon = "email", url = "mailto:you@example.com" }
    ]
    rss_icon = true
```

Supported built-in social icons: `github`, `x`, `twitter`, `bilibili`, `youtube`, `telegram`, `discord`, `linkedin`, `gitlab`, `mastodon`, `bluesky`, `weibo`, `zhihu`, `instagram`, `facebook`, `matrix`, `email` (any custom icon falls back to a clean globe icon). Flat keys (`github_url`, `x_url`, `bilibili_url`, `youtube_url`, `telegram_url`, `email_url`, etc.) also work out of the box.

### 5. Create Content & Preview Locally

```bash
# Create your first post
hugo new posts/hello-world.md

# Create the About page
hugo new about/_index.md

# Start local dev server (including drafts)
hugo server -D
```

Open `http://localhost:1313` in your browser. When you are ready to publish a post, set `draft: false` in its front matter and build static files with `hugo --minify`.

## Writing Posts

Front matter example:

```yaml
---
title: "Post Title"
date: 2026-01-15
description: "Brief description"
tags: ["hugo", "editorial"]
categories: ["writing"]
draft: false
---
```

### Video Embeds

Embed YouTube or Bilibili videos anywhere in the article body:

```markdown
{{< youtube "https://www.youtube.com/watch?v=aqz-KE-bpKQ" >}}
{{< bilibili "https://www.bilibili.com/video/BV1xx411c7mD" >}}

<!-- Or with bare IDs -->
{{< youtube gXT0iZQCYUw >}}
{{< bilibili BV1gj1WzUEVG >}}
```

### Local Search Page

Create `content/search/_index.md`:

```yaml
---
title: "Search"
slug: "search"
outputs:
  - html
---
```

Ensure `[outputs]` in `hugo.toml` includes `home = ["HTML", "RSS", "JSON"]`.

## Development & Verification

Run the automated L1–L3 check gate (template hygiene + JS syntax + zero-warning Hugo build + desktop/mobile Playwright E2E suite):

```powershell
./scripts/check.ps1
```

## License

Released under the [GNU General Public License v3.0 (GPL-3.0)](https://github.com/yezihack/hugo-theme-yearweave/blob/main/LICENSE), preserving full license compatibility with the original [Poison](https://github.com/lukeorth/poison) theme.

## Credits

- Built with inspiration from [Poison](https://github.com/lukeorth/poison) by Luke Orth and [Hyde](https://github.com/mdo/hyde) by Mark Otto.
- Maintained by [yezihack](https://github.com/yezihack).
