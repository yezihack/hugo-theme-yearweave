---
title: "纯静态站点的本地全文检索与随机漫游实现"
date: 2025-08-14T18:30:00+08:00
categories: ["Engineering"]
tags: ["Search", "Fuse.js", "JavaScript", "Hugo"]
description: "在不依赖 Algolia 等外部服务的前提下，基于 Hugo JSON 输出与 Fuse.js 构建毫秒级本地搜索。"
---

静态博客的魅力在于“一份纯静态文件放到哪里都能跑”。为了保持零外部服务依赖，YearWeave 直接通过 Hugo 的自定义输出格式在构建期生成 `index.json`，在客户端完成模糊检索。

## 构建期生成索引

在 `hugo.toml` 中开启首页 `JSON` 输出后，Hugo 会利用 `layouts/_default/index.json` 为所有正文文章生成结构化索引：

- `title`、`summary`、`content`：用于标题与正文加权模糊搜索。
- `permalink`：直接使用 `.RelPermalink`，自动适配根域名与子路径。
- `tags` 与 `tagLinks`：预计算经 `urlize` 与 `relURL` 处理后的标签跳转地址，点击搜索结果中的标签即可直达对应标签页。

## 全局快捷键与随机漫游

1. **快捷键 `Ctrl+K` / `Cmd+K`**：在任意页面按下即可一键直达搜索页并聚焦输入框；在普通阅读态下按 `/` 同样可快速唤起搜索。
2. **搜索历史**：浏览器 `localStorage` 本地记录最近检索词，支持一键复用或清空。
3. **随机文章（Random Article）**：共享同一份 `index.json` 数据源，通过 `data-index-url` 自动感知站点子路径，每次点击都会排除当前页并随机跳转一篇新文章。
