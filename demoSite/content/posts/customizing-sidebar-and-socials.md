---
title: "侧边栏菜单、社交图标与深浅配色配置"
date: 2026-06-18T11:10:00+08:00
categories: ["Guide"]
tags: ["Hugo", "Configuration", "Socials"]
series: "YearWeave Guide"
description: "在 hugo.toml 中灵活定制导航菜单、社交图标数组与明暗双主题色板。"
---

YearWeave 的所有视觉与导航参数集中在 `hugo.toml` 的 `[params]` 下，无需改动任何模板文件即可完成品牌化配置。

## 自定义导航菜单

通过 `params.menu` 配置任意数量的扁平导航入口，键名兼容大小写（`Name`/`name`、`URL`/`url`）：

```toml
[params]
    menu = [
        { Name = "Home", URL = "/" },
        { Name = "Posts", URL = "/posts/" },
        { Name = "Categories", URL = "/categories/" },
        { Name = "Tags", URL = "/tags/" },
        { Name = "About", URL = "/about/" }
    ]
```

## 社交图标配置

推荐使用 `params.socials` 数组精确控制展示顺序，内置 17 种精细矢量图标（`github`、`x`、`twitter`、`bilibili`、`youtube`、`telegram`、`discord`、`linkedin`、`gitlab`、`mastodon`、`bluesky`、`weibo`、`zhihu`、`instagram`、`facebook`、`matrix`、`email`）：

```toml
[params]
    socials = [
        { name = "GitHub", icon = "github", url = "https://github.com/yezihack/hugo-theme-yearweave" },
        { name = "X", icon = "x", url = "https://x.com/your-handle" },
        { name = "Bilibili", icon = "bilibili", url = "https://space.bilibili.com/your-id" },
        { name = "Email", icon = "email", url = "mailto:you@example.com" }
    ]
    rss_icon = true
    rss_section = "posts"
```

同时兼容旧版扁平字段（如 `github_url`、`x_url`、`email_url`），迁移老站零负担。

## 零位移交互保证

左侧栏的搜索框、随机文章按钮、导航条目与社交图标均遵循严格的零位移约束：悬停、聚焦与点击仅改变边框与色彩，不触发像素跳动。
