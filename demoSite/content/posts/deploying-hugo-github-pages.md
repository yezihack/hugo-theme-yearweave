---
title: "使用 GitHub Actions 自动构建并部署 Hugo 静态博客"
date: 2026-03-10T15:00:00+08:00
categories: ["Engineering"]
tags: ["GitHub Actions", "GitHub Pages", "CI/CD", "Hugo"]
series: "YearWeave Guide"
description: "通过官方 GitHub Pages Actions 工作流实现每次 push 自动编译 Hugo 并发布到线上。"
---

你此刻浏览的演示站正是通过仓库里的 `.github/workflows/pages.yml` 自动构建并部署到 GitHub Pages 的。只需一次配置，之后每次向 `main` 分支提交文章，几分钟内即可自动更新上线。

## 核心工作流思路

现代 GitHub Pages 部署不再需要把构建产物推送到 `gh-pages` 分支，而是通过三个官方 Action 串联：

1. `actions/configure-pages@v5`：自动读取仓库的 Pages 根地址（例如 `https://yezihack.github.io/hugo-theme-yearweave`）。
2. `hugo --gc --minify --baseURL "${{ steps.pages.outputs.base_url }}/"`：生成带正确子路径前缀的静态文件。
3. `actions/upload-pages-artifact` + `actions/deploy-pages`：原子化发布到 GitHub Pages。

## 精简 Workflow 模板

```yaml
name: Deploy Hugo Demo to GitHub Pages

on:
  push:
    branches: ["main"]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/configure-pages@v5
        id: pages
      - run: hugo --gc --minify -s demoSite --themesDir .. --baseURL "${{ steps.pages.outputs.base_url }}/"
      - uses: actions/upload-pages-artifact@v3
        with:
          path: ./demoSite/public

  deploy:
    needs: build
    runs-on: ubuntu-latest
    environment:
      name: github-pages
      url: ${{ steps.deployment.outputs.page_url }}
    steps:
      - id: deployment
        uses: actions/deploy-pages@v4
```

## 子路径踩坑提醒

项目型 GitHub Pages 默认挂载在 `/<repo-name>/` 子路径下。YearWeave 已将模板导航、搜索索引、标签链接、字体与代码复制图标全部统一为子路径安全路径，无需手写 `<base href>` 即可正常访问。
