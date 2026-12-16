# YearWeave

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-F2B83E.svg)](https://github.com/yezihack/hugo-theme-yearweave/blob/main/LICENSE)
[![Hugo](https://img.shields.io/badge/Hugo-0.101.0+-179BD7?style=flat&logo=hugo)](https://gohugo.io)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-222222?style=flat&logo=github)](https://yezihack.github.io/hugo-theme-yearweave/)

**[English](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.md) | [简体中文](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.cn.md) | [日本語](https://github.com/yezihack/hugo-theme-yearweave/blob/main/README.ja.md)** | **[ライブデモ](https://yezihack.github.io/hugo-theme-yearweave/)**

> 長く読み返せる文章、整然とした年別アーカイブ、そしてミニマルな編集デザインのための洗練された Hugo テーマ。
>
> 歳月は整然と、言葉は境界なく。（岁月有序，文字无界。）

![YearWeave テーマのスクリーンショット](https://raw.githubusercontent.com/yezihack/hugo-theme-yearweave/main/images/screenshot.png)

## 主な特徴

- **ギャラリー形式の年別アーカイブ** — 記事を年ごとに整理し、折りたたみ開閉・最新記事のフィーチャーカード・右サイドバーからの年ジャンプに対応。
- **バランスの取れた 3 カラム構成** — 固定サイドバー + ゆったりとした本文エリア + ページに応じた右レール（年別ジャンプ / カテゴリ統計 / 人気タグ / リアルタイム追従目次）。
- **ダーク＆ウォームライトのデュアルテーマ** — 深みのあるダーク配色と紙のような温かみのあるライト配色。View Transitions による斜めスキャン切替に対応。
- **執筆ヒートマップ** — 「直近 12 か月」と年別表示を切り替えられる GitHub 風の投稿カレンダー。
- **カテゴリフォーカス＆ 3D タググローブ** — カテゴリ行クリックで最近の投稿をプレビュー表示。タグページではドラッグ回転可能な 3D タグ球体を表示。
- **高速ローカル検索＆ランダム記事** — Fuse.js による全文検索（`Ctrl+K` / `/` ショートカット・検索履歴付き）とワンクリックのランダム記事ジャンプ。
- **技術ブログ向け機能を標準搭載** — ローカル KaTeX 数式、コピーボタン付きコードブロック、タブ切替、Mermaid / PlantUML 図表、YouTube / Bilibili レスポンシブ動画埋め込み。
- **完全レスポンシブ対応** — デスクトップ・タブレット・390px モバイルで横スクロールゼロ、モバイル専用の目次ドロワーを搭載。

## オリジナルの Poison テーマとの主な違い

YearWeave は [Poison](https://github.com/lukeorth/poison)（GPL-3.0）をベースに、複数年にわたる大規模な技術ブログ・アーカイブ向けに全面刷新されています：

- **刷新された 3 カラム編集レイアウト**：固定サイドバー、ゆったりとした中央の本文カラム、ページ種別に応じて変化する右スティッキーレール（年別ジャンプ / カテゴリ統計 / タグクラウド / リアルタイム追従目次）を搭載。
- **ギャラリー形式のトップページと年別アーカイブの分離**：トップページは 1 ページ 10 記事の均一な 5×2 グリッド＋ウィンドウ付きページネーション、`/posts/` は最新記事のフィーチャーカードと折りたたみ年別タイムライン・年ジャンプ（`/posts/#posts-YYYY`）を提供。
- **ネイティブ執筆ヒートマップ**：外部グラフライブラリ不要で直近 12 か月および各年の投稿頻度を可視化。
- **インタラクティブな探索機能**：Fuse.js + `index.json` による高速オフライン検索（`Ctrl+K` / `/`・検索履歴付き）、ランダム記事ボタン、カテゴリフォーカスビュー、ドラッグ回転可能な 3D タググローブを追加。
- **洗練された配色・UI とサブパス完全対応**：View Transitions による斜め切替、ズレのないサイドバー操作、17 種の内蔵 SVG ソーシャルアイコン（`params.socials`）、モバイル目次ドロワー、YouTube/Bilibili ショートコード、GitHub Pages サブパス環境への完全対応を実現。

## クイックスタート

### 1. Hugo と Git のインストール

YearWeave には **Hugo 0.101.0 以上**（Extended 版推奨）と **Git** が必要です。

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

> 最新版のバイナリは [Hugo Releases](https://github.com/gohugoio/hugo/releases) から直接ダウンロードすることもできます。

インストール後、バージョンを確認します：

```bash
hugo version
```

### 2. ローカルブログの作成

```bash
hugo new site my-blog
cd my-blog
git init
```

### 3. YearWeave テーマの導入

```bash
# Git サブモジュールとして追加（推奨）
git submodule add https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave

# または直接クローン
git clone https://github.com/yezihack/hugo-theme-yearweave.git themes/hugo-theme-yearweave
```

### 4. `hugo.toml` の設定

サンプル設定ファイルをブログのルートディレクトリへコピーします：

```bash
cp themes/hugo-theme-yearweave/exampleSite/hugo.toml ./hugo.toml
```

`hugo.toml` を開き、`theme = "hugo-theme-yearweave"` とサイト情報を設定します：

```toml
baseURL = 'https://your-domain.com/'
title = "YearWeave"
theme = "hugo-theme-yearweave"

[Author]
    name = "あなたの名前"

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

    # ソーシャルリンク（配列形式推奨。github_url / x_url / email_url などのフラット指定にも対応）
    socials = [
        { name = "GitHub", icon = "github", url = "https://github.com/your-name" },
        { name = "X", icon = "x", url = "https://x.com/your-handle" },
        { name = "Email", icon = "email", url = "mailto:you@example.com" }
    ]
    rss_icon = true
```

組み込みアイコン：`github`、`x`、`twitter`、`bilibili`、`youtube`、`telegram`、`discord`、`linkedin`、`gitlab`、`mastodon`、`bluesky`、`weibo`、`zhihu`、`instagram`、`facebook`、`matrix`、`email`（その他の名前を指定すると地球アイコンが表示されます）。`github_url`、`x_url`、`bilibili_url`、`email_url` などのフラット記述もそのまま利用できます。

### 5. 記事の作成とローカルプレビュー

```bash
# 最初の記事を作成
hugo new posts/hello-world.md

# About ページを作成
hugo new about/_index.md

# ローカル開発サーバーを起動（-D で下書きも表示）
hugo server -D
```

ブラウザで `http://localhost:1313` を開くとリアルタイムプレビューできます。記事を公開する際は Front Matter の `draft` を `false` に変更し、`hugo --minify` で `public/` に本番用ファイルをビルドしてください。

## 記事の執筆

### Front Matter の例

```yaml
---
title: "記事タイトル"
date: 2026-01-15
description: "記事の簡単な概要"
tags: ["hugo", "ブログ"]
categories: ["エッセイ"]
draft: false
---
```

### 動画の埋め込み

記事本文の好きな位置に YouTube や Bilibili の動画を埋め込めます：

```markdown
{{< youtube "https://www.youtube.com/watch?v=aqz-KE-bpKQ" >}}
{{< bilibili "https://www.bilibili.com/video/BV1xx411c7mD" >}}

<!-- 動画 ID だけの指定も可能 -->
{{< youtube gXT0iZQCYUw >}}
{{< bilibili BV1gj1WzUEVG >}}
```

### ローカル検索ページ

`content/search/_index.md` を作成します：

```yaml
---
title: "Search"
slug: "search"
outputs:
  - html
---
```

`hugo.toml` の `[outputs]` に `home = ["HTML", "RSS", "JSON"]` が含まれていることを確認してください。

## 開発と自動検証

L1–L3 の自動検証ゲート（テンプレート検査・JS 構文チェック・警告ゼロの Hugo ビルド・デスクトップ＆モバイルの Playwright E2E テスト）を実行します：

```powershell
./scripts/check.ps1
```

## ライセンス

オリジナルの [Poison](https://github.com/lukeorth/poison) テーマとのライセンス互換性を保ち、[GNU General Public License v3.0 (GPL-3.0)](https://github.com/yezihack/hugo-theme-yearweave/blob/main/LICENSE) の下で公開されています。

## クレジット

- Luke Orth 氏の [Poison](https://github.com/lukeorth/poison) および Mark Otto 氏の [Hyde](https://github.com/mdo/hyde) から着想を得て開発されました。
- メンテナー：[yezihack](https://github.com/yezihack)
