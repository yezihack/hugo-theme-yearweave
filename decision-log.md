# Overnight Contract Decision Log

Date: 2026-12-16

## 1. Menu Items Showing 3 Instead of 5 (`exampleSite/hugo.toml`)
- **Finding**: Building `exampleSite/hugo.toml` cleanly with `hugo` / `hugo server` renders all 5 items (`01 Home`, `02 Posts`, `03 Categories`, `04 Tags`, `05 About`) in exact order on every route. Three pre-existing `hugo.exe server` processes and an outdated `exampleSite/public/` build (from Dec 4) were present in the environment; in addition, `layouts/partials/sidebar/menu.html` had a real case-sensitivity defect under Hugo v0.114.0 (lowercase `{name, url}` keys rendered blank `<a>` elements) and did not support `.Site.Menus.main` fallback or `relURL` subpath normalization.
- **Decision**: Hardened `layouts/partials/sidebar/menu.html` to handle both uppercase/lowercase keys (`Name`/`name`, `URL`/`url`), `relURL` + trailing-slash active-state matching, and `.Site.Menus.main` fallback; tightened short-screen (`max-height: 760px`) sidebar spacing so all 5 items stay visible without clipping; added permanent automated tests in `scripts/verify_e2e.py`. Did not kill user-owned `hugo.exe` background processes (non-destructive boundary).

## 2. Homepage Year-Jump Behavior (`assets/js/year-collapse.js`)
- **Decision**: On `/` (which paginates 10 posts per page and does not contain older years or all posts of the latest year), clicking any year in `.page-rail` navigates to `/posts/#posts-YYYY`, where `year-collapse.js` automatically expands that year section and scrolls to it. On `/posts/` (same pathname and section present), clicking a year expands and scrolls in-place without full reload.

## 3. Removing `<base href="{{ .Permalink }}" />` (`layouts/partials/head/meta.html`)
- **Decision**: Removed `<base href>` while keeping `<link rel="canonical">` and OpenGraph URL tags, and migrated internal theme links (`index.json`, `post/info.html`, `post/navigation.html`, `sidebar/title.html`, `socials.html`, `404.html`) to `.RelPermalink` / `relURL`. This makes static previews and staging builds work reliably on any host or port without redirecting CSS/JS/fetch/anchors to `https://example.com/`.

## 4. Pagination Windowing & Post Count on Homepage
- **Decision**: Windowed `#page-nav` to show first page, last page, and `±2` around current page with `…` ellipses (replacing 27 raw buttons), and passed total post count (`TotalCount`) from `layouts/index.html` to `gallery.html` so the homepage header reflects total archive posts rather than the current page slice (`10`).
