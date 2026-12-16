#!/usr/bin/env python3
"""
L3 End-to-End Runtime & Visual Invariant Proof for hugo-theme-yearweave.

Verifies:
1. Sidebar icon zero-jump invariant across dark & light modes (rest / hover / active)
   and absence of legacy blue ::before bar or clipped mobile Ctrl+K badge.
2. Sidebar menu completeness (all 5 exampleSite/hugo.toml items rendered in order 01-05)
   plus case-insensitive {name, url} config support.
3. Year-jump navigation from Home (/) -> /posts/#posts-YYYY and in-page on /posts/.
4. Site-wide static-preview resilience (non-matching baseURL), valid JSON-LD & ISO dates,
   search results & tag links, random post, absence of deleted floating-menu widget,
   YearWeave branding & bottom-left footer attribution, TOC initial active heading & drawer,
   categories focus modal, tags 3D globe, heatmap, code copy buttons, RSS link hygiene,
   and zero mobile/desktop horizontal overflow.
"""

import argparse
import http.server
import json
import os
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from playwright.sync_api import sync_playwright


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server(directory):
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=directory, **kwargs)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, f"http://127.0.0.1:{port}"


def check_lowercase_menu_compat(repo_root):
    """Verify lowercase {name, url} menu keys render properly in Hugo."""
    tmp = tempfile.mkdtemp(prefix="yearweave-menu-case-")
    try:
        os.makedirs(os.path.join(tmp, "content", "posts"), exist_ok=True)
        shutil.copy(
            os.path.join(repo_root, "exampleSite", "content", "posts", "dlna-casting-to-xiaomi-speaker.md"),
            os.path.join(tmp, "content", "posts", "sample.md"),
        )
        toml = open(os.path.join(repo_root, "exampleSite", "hugo.toml"), encoding="utf-8").read()
        parent_dir = os.path.dirname(repo_root).replace("\\", "/")
        theme_name = os.path.basename(repo_root)
        toml = re.sub(r'(?m)^theme\s*=\s*["\'][^"\']+["\']', f'theme = "{theme_name}"', toml, count=1)
        toml = f'themesDir = "{parent_dir}"\n' + toml
        toml = re.sub(
            r"menu = \[[\s\S]*?\]",
            'menu = [\n'
            '        {name = "Home", url = "/"},\n'
            '        {Name = "Posts", URL = "/posts/"},\n'
            '        {name = "Categories", url = "/categories/"},\n'
            '        {Name = "Tags", URL = "/tags/"},\n'
            '        {name = "About", url = "/about/"}\n'
            '    ]',
            toml,
            count=1,
        )
        open(os.path.join(tmp, "hugo.toml"), "w", encoding="utf-8").write(toml)
        out_dir = os.path.join(tmp, "public")
        subprocess.run(["hugo", "--noBuildLock", "-s", tmp, "-d", out_dir], check=True, stdout=subprocess.DEVNULL)
        html = open(os.path.join(out_dir, "index.html"), encoding="utf-8").read()
        nav = re.findall(r'<nav class="side-nav"[\s\S]*?</nav>', html)[0]
        links = re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)</a>', nav)
        expected = [("/", "Home"), ("/posts/", "Posts"), ("/categories/", "Categories"), ("/tags/", "Tags"), ("/about/", "About")]
        assert links == expected, f"Case-insensitive menu check failed: got {links}, expected {expected}"

        # Also test flat *_url social params (github_url, x_url, bilibili_url, bare email_url)
        toml_flat = re.sub(r"socials = \[[\s\S]*?\]", "", toml, count=1)
        toml_flat = toml_flat.replace(
            "rss_icon = true",
            'github_url = "https://github.com/example"\n'
            '    x_url = "https://x.com/example"\n'
            '    bilibili_url = "https://space.bilibili.com/123"\n'
            '    email_url = "hello@example.com"\n'
            '    rss_icon = true',
            1,
        )
        open(os.path.join(tmp, "hugo.toml"), "w", encoding="utf-8").write(toml_flat)
        out_dir2 = os.path.join(tmp, "public_flat")
        subprocess.run(["hugo", "--noBuildLock", "-s", tmp, "-d", out_dir2], check=True, stdout=subprocess.DEVNULL)
        html2 = open(os.path.join(out_dir2, "index.html"), encoding="utf-8").read()
        socials = re.findall(r'data-social="([^"]+)"[^>]*href="([^"]+)"', html2)
        expected_socials = [
            ("github", "https://github.com/example"),
            ("x", "https://x.com/example"),
            ("bilibili", "https://space.bilibili.com/123"),
            ("email", "mailto:hello@example.com"),
            ("rss", "/posts/index.xml"),
        ]
        assert socials == expected_socials, f"Flat *_url socials check failed: got {socials}, expected {expected_socials}"
        print("  [PASS] Lowercase/mixed-case params.menu & flat *_url socials (github/x/bilibili/email/rss) verified.")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def run_suite(build_dir, repo_root, screenshots_dir=None):
    if screenshots_dir:
        os.makedirs(screenshots_dir, exist_ok=True)

    # First verify built HTML artifacts on disk (index.json & meta dates)
    idx_path = os.path.join(build_dir, "index.json")
    assert os.path.exists(idx_path), "index.json missing in build output"
    idx_data = json.load(open(idx_path, encoding="utf-8"))
    assert isinstance(idx_data, list) and len(idx_data) > 50, f"index.json unexpected size: {len(idx_data)}"
    assert idx_data[0]["permalink"].startswith("/"), f"index.json permalink must be relative, got: {idx_data[0]['permalink']}"
    assert "tagLinks" in idx_data[0], "index.json missing tagLinks mapping"
    print(f"  [PASS] index.json valid ({len(idx_data)} posts, relative permalinks + tagLinks).")

    check_lowercase_menu_compat(repo_root)

    # Serve static build with original baseURL='https://example.com/' to prove static-preview resilience!
    httpd, base = start_server(build_dir)
    failures = []

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            context = browser.new_context(viewport={"width": 1440, "height": 900})
            page = context.new_page()

            runtime_errors = []
            page.on("pageerror", lambda e: runtime_errors.append(f"pageerror: {e}"))
            page.on("console", lambda m: runtime_errors.append(f"console.error: {m.text}") if m.type == "error" else None)
            page.on("response", lambda r: runtime_errors.append(f"HTTP {r.status}: {r.url}") if r.status >= 400 and not r.url.endswith("/404.html") else None)

            # 1. Verify all 5 menu items on every primary route + meta ISO dates + valid JSON-LD + no broken images
            expected_menu = [
                ("Home", "/"),
                ("Posts", "/posts/"),
                ("Categories", "/categories/"),
                ("Tags", "/tags/"),
                ("About", "/about/"),
            ]
            for route in ["/", "/posts/", "/categories/", "/tags/", "/about/", "/search/"]:
                resp = page.goto(base + route, wait_until="networkidle")
                assert resp.status == 200, f"{route} returned {resp.status}"
                items = page.evaluate("""() => Array.from(document.querySelectorAll('.side-nav > a')).map(a => ({
                    text: a.textContent.trim(),
                    href: a.getAttribute('href'),
                    active: a.classList.contains('is-active'),
                    visible: a.getBoundingClientRect().height > 0
                }))""")
                got = [(i["text"], i["href"]) for i in items]
                assert got == expected_menu, f"Menu mismatch on {route}: {got} != {expected_menu}"
                assert all(i["visible"] for i in items), f"Hidden menu item on {route}: {items}"
                if route != "/search/":
                    active_hrefs = [i["href"] for i in items if i["active"]]
                    assert active_hrefs == [route], f"Expected active={route}, got {active_hrefs}"

                # Meta ISO-8601 date & JSON-LD validation
                meta_check = page.evaluate("""() => {
                    const upd = document.querySelector('meta[property="og:updated_time"]')?.getAttribute('content') || '';
                    const baseEl = document.querySelector('base');
                    const lds = Array.from(document.querySelectorAll('script[type="application/ld+json"]')).map(s => s.textContent);
                    const brokenImgs = Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src);
                    return { upd, hasBase: !!baseEl, lds, brokenImgs };
                }""")
                assert not meta_check["hasBase"], f"<base> tag must not exist on {route}"
                assert re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", meta_check["upd"]), f"Bad og:updated_time on {route}: {meta_check['upd']}"
                assert not meta_check["brokenImgs"], f"Broken images on {route}: {meta_check['brokenImgs']}"
                for raw_ld in meta_check["lds"]:
                    json.loads(raw_ld)

            print("  [PASS] All 5 menu items, active states, ISO dates, JSON-LD, and images verified across 6 routes.")

            # 2. Bug #1 Regression Gate: Zero icon jump across dark & light modes (rest / hover / active)
            for mode in ["dark", "light"]:
                page.goto(base + "/", wait_until="networkidle")
                if mode == "light":
                    page.evaluate("document.body.classList.remove('dark-theme')")
                else:
                    page.evaluate("document.body.classList.add('dark-theme')")
                page.wait_for_timeout(150)

                for sel in [".sidebar-search-box", ".sidebar-random-box"]:
                    page.mouse.move(5, 5)
                    page.wait_for_timeout(300)

                    def probe(selector):
                        return page.evaluate("""(s) => {
                            const box = document.querySelector(s);
                            const svg = box.querySelector('svg');
                            const br = box.getBoundingClientRect();
                            const sr = svg.getBoundingClientRect();
                            const cs = getComputedStyle(box);
                            const bef = getComputedStyle(box, '::before');
                            const sc = box.querySelector('.search-shortcut');
                            const scs = sc ? getComputedStyle(sc) : null;
                            return {
                                boxX: br.x, boxY: br.y,
                                svgX: sr.x, svgY: sr.y, svgW: sr.width, svgH: sr.height,
                                padL: cs.paddingLeft, bg: cs.backgroundColor,
                                beforeContent: bef.content,
                                scBg: scs ? scs.backgroundColor : null,
                                scBorderW: scs ? scs.borderTopWidth : null
                            };
                        }""", selector)

                    rest = probe(sel)
                    box_el = page.locator(sel)
                    box_el.hover()
                    page.wait_for_timeout(350)
                    hov = probe(sel)

                    # Simulate press (:active) without completing click navigation
                    bb = box_el.bounding_box()
                    page.mouse.move(bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2)
                    page.mouse.down()
                    page.wait_for_timeout(150)
                    act = probe(sel)
                    # Move off before mouseup to avoid triggering click navigation
                    page.mouse.move(5, 5)
                    page.mouse.up()

                    for state_name, st in [("hover", hov), ("active", act)]:
                        dx = abs(st["svgX"] - rest["svgX"])
                        dy = abs(st["svgY"] - rest["svgY"])
                        dw = abs(st["svgW"] - rest["svgW"])
                        assert dx <= 0.5 and dy <= 0.5 and dw <= 0.5, (
                            f"Icon jumped on {sel} ({mode}/{state_name}): dx={dx}, dy={dy}, dw={dw} | rest={rest} vs {st}"
                        )
                        assert st["beforeContent"] == "none", f"Legacy ::before leaked on {sel} ({mode}/{state_name}): {st['beforeContent']}"
                        assert st["bg"] == "rgba(0, 0, 0, 0)", f"Legacy background leaked on {sel} ({mode}/{state_name}): {st['bg']}"
                        if st["scBg"] is not None:
                            assert st["scBg"] == "rgba(0, 0, 0, 0)", f"Legacy Ctrl+K pill bg leaked ({mode}/{state_name}): {st['scBg']}"
                            assert st["scBorderW"] == "0px", f"Legacy Ctrl+K border leaked ({mode}/{state_name}): {st['scBorderW']}"

                if screenshots_dir and mode == "dark":
                    page.locator(".sidebar-search-box").hover()
                    page.wait_for_timeout(350)
                    page.screenshot(
                        path=os.path.join(screenshots_dir, "proof-01-desktop-sidebar-search-hover-dark.png"),
                        clip={"x": 0, "y": 0, "width": 320, "height": 720},
                    )
                    page.mouse.move(5, 5)
                    page.wait_for_timeout(200)
                if screenshots_dir and mode == "light":
                    page.locator(".sidebar-search-box").hover()
                    page.wait_for_timeout(350)
                    page.screenshot(
                        path=os.path.join(screenshots_dir, "proof-02-desktop-sidebar-search-hover-light.png"),
                        clip={"x": 0, "y": 0, "width": 320, "height": 720},
                    )
                    page.mouse.move(5, 5)

            print("  [PASS] Bug #1: Zero icon jump (dx=0, dy=0) in dark & light modes on hover/active.")

            # 3. Bug #3 Regression Gate: Year jump from Home (/) -> /posts/#posts-2024 AND in-page on /posts/
            page.goto(base + "/", wait_until="networkidle")
            # Also verify gallery count on Home matches total archive count (not paginated 10!)
            home_count = int(page.locator(".gallery-count").evaluate("el => parseInt(el.textContent, 10)"))
            assert home_count > 100, f"Home gallery-count should show total posts, got {home_count}"
            # Verify RSS link has no double slash and returns 200
            rss_href = page.locator('a.social[title="RSS Feed"]').get_attribute("href")
            assert "//" not in rss_href.replace("http://", "").replace("https://", ""), f"Double slash in RSS href: {rss_href}"
            rss_status = page.evaluate("(u) => fetch(u).then(r => r.status)", rss_href)
            assert rss_status == 200, f"RSS feed {rss_href} returned {rss_status}"

            # Click 2024 on Home page!
            with page.expect_navigation(wait_until="networkidle"):
                page.locator('.page-rail a[href*="#posts-2024"]').click()
            page.wait_for_timeout(800)
            assert "/posts/" in page.url and page.url.endswith("#posts-2024"), f"Home year jump failed: {page.url}"
            sec2024 = page.locator('.year-section[data-year="2024"]')
            assert sec2024.count() == 1, "2024 section missing after jump"
            assert not sec2024.evaluate("el => el.classList.contains('is-collapsed')"), "2024 should be expanded after jump"
            assert sec2024.locator(".year-header").get_attribute("aria-expanded") == "true"
            scroll_after_2024 = page.evaluate("document.querySelector('.wrapper').scrollTop")
            assert scroll_after_2024 > 200, f"Expected wrapper scrollTop > 200 after jumping to 2024, got {scroll_after_2024}"

            # Visual layout invariant: card .post-category must not overlap .post-arrow, and .rail-list titles must not clip outside .page-rail
            layout_check = page.evaluate("""() => {
                const overlaps = [];
                document.querySelectorAll('.year-section[data-year="2024"] .post-item').forEach(card => {
                    const cat = card.querySelector('.post-category');
                    const arr = card.querySelector('.post-arrow');
                    if (cat && arr) {
                        const cr = cat.getBoundingClientRect();
                        const ar = arr.getBoundingClientRect();
                        if (cr.right > ar.left + 1) overlaps.push({cat: cat.textContent, crRight: cr.right, arLeft: ar.left});
                    }
                });
                const rail = document.querySelector('.page-rail');
                const railRect = rail.getBoundingClientRect();
                const clipped = [];
                document.querySelectorAll('.page-rail .rail-list a > span:first-child').forEach(sp => {
                    const r = sp.getBoundingClientRect();
                    if (r.right > railRect.right + 2) clipped.push({text: sp.textContent.slice(0, 20), rRight: r.right, railRight: railRect.right});
                });
                return { overlaps, clipped };
            }""")
            assert not layout_check["overlaps"], f"Card category overlaps arrow: {layout_check['overlaps']}"
            assert not layout_check["clipped"], f"Right rail title clipped: {layout_check['clipped']}"

            if screenshots_dir:
                page.screenshot(path=os.path.join(screenshots_dir, "proof-03-year-jump-home-to-2024.png"))

            # Now click 2020 in-page on /posts/
            page.locator('.page-rail a[href*="#posts-2020"]').click()
            page.wait_for_timeout(800)
            assert page.url.endswith("#posts-2020"), f"In-page year jump hash mismatch: {page.url}"
            sec2020 = page.locator('.year-section[data-year="2020"]')
            assert not sec2020.evaluate("el => el.classList.contains('is-collapsed')"), "2020 should be expanded"
            scroll_after_2020 = page.evaluate("document.querySelector('.wrapper').scrollTop")
            assert scroll_after_2020 > scroll_after_2024, f"Expected deeper scroll for 2020: {scroll_after_2020} <= {scroll_after_2024}"

            print(f"  [PASS] Bug #3: Home->2024 jump (scrollTop={scroll_after_2024}) & in-page 2020 jump (scrollTop={scroll_after_2020}).")

            # 4. Verify deprecated circular floating menu is completely absent & YearWeave brand/footer are active
            page.goto(base + "/", wait_until="networkidle")
            brand_check = page.evaluate("""() => {
                const brand = document.querySelector('.brand-word-link')?.textContent?.trim() || '';
                const lead = document.querySelector('.sidebar-sticky .lead')?.textContent?.trim() || '';
                const logo = document.querySelector('.brand-mark-link img');
                const foot = document.querySelector('.sidebar-foot .footnote');
                const footThemeLink = foot ? foot.querySelector('a[href*="hugo-theme-yearweave"]') : null;
                const floatingCount = document.querySelectorAll('.floating-menu-container, #floatingBtn').length;
                return {
                    brand,
                    lead,
                    logoLoaded: !!(logo && logo.complete && logo.naturalWidth > 0),
                    footText: foot ? foot.textContent.trim() : '',
                    hasRepoLink: !!footThemeLink,
                    floatingCount
                };
            }""")
            assert brand_check["brand"] == "YearWeave", f"Unexpected brand: {brand_check}"
            assert "岁月有序" in brand_check["lead"], f"Unexpected sidebar intro: {brand_check}"
            assert brand_check["logoLoaded"], f"Logo failed to load: {brand_check}"
            assert brand_check["hasRepoLink"] and "GPL-3.0 License" in brand_check["footText"], f"Bottom-left footer mismatch: {brand_check}"
            assert brand_check["floatingCount"] == 0, f"Floating menu must be removed, found {brand_check['floatingCount']}"

            # Verify sidebar socials (GitHub, X, RSS) render cleanly with zero-shift hover in dark & light modes
            socials_info = page.evaluate("""() => Array.from(document.querySelectorAll('.sidebar-socials .social')).map(a => {
                const r = a.getBoundingClientRect();
                return {
                    id: a.dataset.social,
                    href: a.getAttribute('href'),
                    rel: a.getAttribute('rel') || '',
                    hasSvg: !!a.querySelector('svg'),
                    w: Math.round(r.width),
                    h: Math.round(r.height)
                };
            })""")
            assert [s["id"] for s in socials_info] == ["github", "x", "rss"], f"Unexpected sidebar socials: {socials_info}"
            assert all(s["hasSvg"] and s["w"] >= 32 and s["h"] >= 32 and "noopener" in s["rel"] for s in socials_info), f"Invalid social icon geometry/rel: {socials_info}"

            for smode in ["dark", "light"]:
                if smode == "light":
                    page.evaluate("document.body.classList.remove('dark-theme')")
                else:
                    page.evaluate("document.body.classList.add('dark-theme')")
                page.wait_for_timeout(120)
                first_soc = page.locator('.sidebar-socials .social[data-social="x"]')
                page.mouse.move(5, 5)
                page.wait_for_timeout(150)
                r0 = first_soc.bounding_box()
                first_soc.hover()
                page.wait_for_timeout(200)
                r1 = first_soc.bounding_box()
                assert abs(r1["x"] - r0["x"]) <= 0.5 and abs(r1["y"] - r0["y"]) <= 0.5, f"Social icon shifted on hover ({smode}): {r0} vs {r1}"
            page.evaluate("document.body.classList.add('dark-theme')")
            print("  [PASS] YearWeave brand/logo/intro/footer, socials (GitHub/X/RSS zero-shift), & floating-menu removal verified.")

            # 4b. Paginated pages consistency (exact 10 visible cards on pages 1, 2, 3, 5 + compact bottom spacing)
            for p_route in ["/", "/page/2/", "/page/3/", "/page/5/"]:
                resp = page.goto(base + p_route, wait_until="networkidle")
                assert resp.status == 200, f"{p_route} returned {resp.status}"
                p_metrics = page.evaluate("""() => {
                    const cards = Array.from(document.querySelectorAll('.gallery-archive .post-item'));
                    const visibleCards = cards.filter(c => {
                        const r = c.getBoundingClientRect();
                        return r.width > 0 && r.height > 0;
                    });
                    const featureCount = document.querySelectorAll('.gallery-feature').length;
                    const emptyTags = Array.from(document.querySelectorAll('.gallery-archive .post-tag')).filter(el => !el.textContent.trim()).length;
                    const lastCard = visibleCards[visibleCards.length - 1];
                    const nav = document.getElementById('page-nav');
                    const mainEl = document.querySelector('main.content');
                    const wrapper = document.querySelector('.wrapper');
                    const cardToNav = (lastCard && nav) ? Math.round(nav.getBoundingClientRect().top - lastCard.getBoundingClientRect().bottom) : -1;
                    const navToBottom = (nav && mainEl) ? Math.round(mainEl.getBoundingClientRect().bottom - nav.getBoundingClientRect().bottom) : -1;
                    let scrollBottomGap = -1;
                    if (nav && wrapper) {
                        const navBottomInScroll = nav.getBoundingClientRect().bottom - wrapper.getBoundingClientRect().top + wrapper.scrollTop;
                        scrollBottomGap = Math.round(wrapper.scrollHeight - navBottomInScroll);
                    }
                    return {
                        total: cards.length,
                        visible: visibleCards.length,
                        featureCount,
                        emptyTags,
                        cardToNav,
                        navToBottom,
                        scrollBottomGap
                    };
                }""")
                assert p_metrics["visible"] == 10, f"Expected exactly 10 visible cards on {p_route}, got {p_metrics}"
                assert p_metrics["featureCount"] == 0, f"Paginated page {p_route} must not render .gallery-feature: {p_metrics}"
                assert p_metrics["emptyTags"] == 0, f"Empty tag pill rendered on {p_route}: {p_metrics}"
                assert 12 <= p_metrics["cardToNav"] <= 48, f"Excessive gap above pagination on {p_route}: {p_metrics['cardToNav']}px"
                assert 20 <= p_metrics["navToBottom"] <= 64, f"Excessive bottom whitespace below pagination on {p_route}: {p_metrics['navToBottom']}px"
                assert 20 <= p_metrics["scrollBottomGap"] <= 64, f"Excessive scroll bottom whitespace below pagination on {p_route}: {p_metrics['scrollBottomGap']}px"

                if p_route == "/page/5/":
                    page.evaluate("const w = document.querySelector('.wrapper'); w.scrollTop = w.scrollHeight;")
                    page.wait_for_timeout(200)
                    sb_top = page.evaluate("Math.round(document.querySelector('.sidebar').getBoundingClientRect().top)")
                    assert abs(sb_top) <= 2, f"Sidebar scrolled off-screen on wide viewport: top={sb_top}px"
                    if screenshots_dir:
                        page.screenshot(path=os.path.join(screenshots_dir, "proof-06-page5-10cards-bottom.png"))
            print("  [PASS] Paginated pages (/, /page/2/, /page/3/, /page/5/) each show exactly 10 cards with compact bottom spacing.")

            # 5. Heatmap & year selector on /posts/
            page.goto(base + "/posts/", wait_until="networkidle")
            assert page.locator(".gallery-feature").count() == 1, "/posts/ archive should show featured latest article"
            assert page.locator(".floating-menu-container, #floatingBtn").count() == 0, "Floating menu present on /posts/"
            hm_cells = page.locator(".heatmap-cell").count()
            assert hm_cells > 300, f"Expected >300 heatmap cells, got {hm_cells}"
            page.select_option("#heatmap-select", "2024")
            page.wait_for_timeout(150)
            hm_2024_count = int(page.locator("#heatmap-count").text_content().strip())
            assert hm_2024_count == 24, f"Expected 24 heatmap contributions for 2024, got {hm_2024_count}"
            print("  [PASS] Heatmap renders and switches year cleanly (2024 -> 24).")

            # 6. Search page: query + result link + tag link (regression for /tagsdocker bug!)
            page.goto(base + "/search/", wait_until="networkidle")
            page.fill("#search-input", "docker")
            page.wait_for_timeout(500)
            res_count = page.locator(".search-result-item").count()
            assert res_count > 10, f"Expected >10 search results for docker, got {res_count}"
            first_res_href = page.locator(".search-result-title").first.get_attribute("href")
            assert first_res_href.startswith("/posts/"), f"Search result href should be relative /posts/..., got {first_res_href}"
            first_tag_href = page.locator(".search-result-tag").first.get_attribute("href")
            assert first_tag_href.startswith("/tags/") and first_tag_href.endswith("/"), f"Broken search tag href: {first_tag_href}"
            tag_status = page.evaluate("(u) => fetch(u).then(r => r.status)", first_tag_href)
            assert tag_status == 200, f"Search result tag {first_tag_href} returned {tag_status}"
            print(f"  [PASS] Search returned {res_count} results; tag link {first_tag_href} -> HTTP 200.")

            # 7. Categories focus overlay + term page + Tags 3D globe + rail taxonomy links
            page.goto(base + "/categories/", wait_until="networkidle")
            page.locator(".cat-row").first.click()
            page.wait_for_timeout(300)
            assert page.locator("#cat-focus").evaluate("el => el.classList.contains('on')")
            cat_more = page.locator("#cat-focus-more").get_attribute("href")
            page.keyboard.press("Escape")
            page.wait_for_timeout(200)
            assert not page.locator("#cat-focus").evaluate("el => el.classList.contains('on')")
            resp = page.goto(base + cat_more, wait_until="networkidle")
            assert resp.status == 200 and page.locator(".post-item").count() > 0

            page.goto(base + "/tags/", wait_until="networkidle")
            assert page.locator(".tag-globe").count() == 1
            first_rail_tag = page.locator(".page-rail .rail-tags a").first.get_attribute("href")
            resp = page.goto(base + first_rail_tag, wait_until="networkidle")
            assert resp.status == 200 and page.locator(".post-item").count() > 0
            print("  [PASS] Categories overlay/term & Tags 3D globe/rail links verified.")

            # 8. Single post page: TOC initial active heading, no emoji, copy button, prev/next relative links, theme toggle
            page.goto(base + "/", wait_until="networkidle")
            post_href = page.locator(".post-item-link").first.get_attribute("href")
            page.goto(base + post_href, wait_until="networkidle")
            toc_check = page.evaluate("""() => {
                const active = document.querySelector("#TableOfContents li.active > a");
                const first = document.querySelector("#TableOfContents li > a");
                const h4Before = getComputedStyle(document.querySelector(".toc-wrapper h4"), "::before").content;
                const copyCount = document.querySelectorAll(".copy-button").length;
                const prevHref = document.querySelector(".previous-post a")?.getAttribute("href") || "";
                const pubTime = document.querySelector('meta[property="article:published_time"]')?.getAttribute("content") || "";
                return {
                    activeText: active ? active.textContent.trim() : null,
                    firstText: first ? first.textContent.trim() : null,
                    h4Before,
                    copyCount,
                    prevHref,
                    pubTime
                };
            }""")
            assert toc_check["activeText"] == toc_check["firstText"], f"Initial TOC active heading should be first heading, got {toc_check}"
            assert toc_check["h4Before"] == "none", f"Legacy TOC emoji still present: {toc_check['h4Before']}"
            assert toc_check["copyCount"] > 0, "Expected code copy buttons on post"
            assert toc_check["prevHref"].startswith("/posts/"), f"Prev post href should be relative: {toc_check['prevHref']}"
            assert re.match(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", toc_check["pubTime"]), f"Bad article:published_time: {toc_check['pubTime']}"

            # Test theme toggle button
            was_dark = page.evaluate("document.body.classList.contains('dark-theme')")
            page.click(".btn-light-dark")
            page.wait_for_timeout(450)
            now_dark = page.evaluate("document.body.classList.contains('dark-theme')")
            assert now_dark != was_dark, "Theme toggle button did not switch dark-theme class"
            # Switch back to dark
            page.click(".btn-light-dark")
            page.wait_for_timeout(450)
            print("  [PASS] Single post TOC, ISO published_time, copy buttons, prev/next links, and theme toggle verified.")

            # 9. Deterministic KaTeX math post verification (proves KaTeX fonts load with HTTP 200)
            resp = page.goto(base + "/posts/fsrs-algorithm/", wait_until="networkidle")
            assert resp.status == 200 and page.locator(".katex").count() > 0, "Expected KaTeX math rendering on /posts/fsrs-algorithm/"

            # 10. Random Article button navigates cleanly to a local post
            page.goto(base + "/", wait_until="networkidle")
            with page.expect_navigation(wait_until="networkidle"):
                page.click("#random-post-btn")
            assert "/posts/" in page.url, f"Random article did not navigate to /posts/...: {page.url}"
            print(f"  [PASS] KaTeX math fonts (HTTP 200) & Random Article ({page.url.replace(base, '')}) verified.")

            # 10. Short desktop (1280x720) & Mobile (390x844) layout, overflow, and mobile TOC drawer
            page.set_viewport_size({"width": 1280, "height": 720})
            page.goto(base + "/", wait_until="networkidle")
            short_nav_vis = page.evaluate("""() => {
                const items = Array.from(document.querySelectorAll('.side-nav > a'));
                return items.every(a => {
                    const r = a.getBoundingClientRect();
                    return r.top >= 0 && r.bottom <= window.innerHeight;
                });
            }""")
            assert short_nav_vis, "All 5 nav items must be visible in 1280x720 viewport without scrolling"

            page.set_viewport_size({"width": 390, "height": 844})
            for route in ["/", "/posts/", "/categories/", "/tags/", "/about/", "/search/", post_href]:
                page.goto(base + route, wait_until="networkidle")
                ov = page.evaluate("({sw: document.documentElement.scrollWidth, iw: window.innerWidth})")
                assert ov["sw"] <= ov["iw"] + 2, f"Horizontal overflow on mobile 390px {route}: {ov}"

            page.goto(base + "/", wait_until="networkidle")
            sc_display = page.evaluate("getComputedStyle(document.querySelector('.sidebar-search-box .search-shortcut')).display")
            assert sc_display == "none", f"Mobile Ctrl+K shortcut must be hidden, got display={sc_display}"
            if screenshots_dir:
                page.screenshot(path=os.path.join(screenshots_dir, "proof-04-mobile-home-390.png"))

            # Mobile TOC drawer
            page.goto(base + post_href, wait_until="networkidle")
            assert page.locator(".floating-menu-container, #floatingBtn").count() == 0, "Floating menu present on post page"
            page.click(".mobile-toc-toggle")
            page.wait_for_timeout(250)
            assert page.evaluate("document.body.classList.contains('toc-open')")
            if screenshots_dir:
                page.screenshot(path=os.path.join(screenshots_dir, "proof-05-mobile-toc-drawer-390.png"))
            page.keyboard.press("Escape")
            page.wait_for_timeout(200)
            assert not page.evaluate("document.body.classList.contains('toc-open')")

            # Pagination check on /page/2/
            resp = page.goto(base + "/page/2/", wait_until="networkidle")
            assert resp.status == 200
            pag_buttons = page.locator("#page-nav a, #page-nav .current").count()
            assert pag_buttons <= 10, f"Pagination should be windowed (<=10 items), got {pag_buttons}"

            print("  [PASS] 1280x720 & 390x844 responsive layouts, mobile shortcut hide, TOC drawer, and pagination verified.")

            if runtime_errors:
                failures.extend(runtime_errors)
            browser.close()
    finally:
        httpd.shutdown()

    if failures:
        print("FAILURES DETECTED:", file=sys.stderr)
        for f in failures:
            print("  -", f, file=sys.stderr)
        sys.exit(1)

    print("  [PASS] 0 console errors, 0 page errors, 0 HTTP 4xx/5xx across entire E2E suite.")


def verify_demo_subpath(demo_root: str, screenshots_dir: str | None):
    """Verify demoSite deployed under GitHub Pages project subpath (/hugo-theme-yearweave/)."""
    sub = "/hugo-theme-yearweave"
    httpd, base = start_server(demo_root)
    demo_errors = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            ctx = browser.new_context(viewport={"width": 1500, "height": 960})
            page = ctx.new_page()
            page.on("console", lambda m: demo_errors.append(f"demo console.{m.type}: {m.text}") if m.type == "error" else None)
            page.on("pageerror", lambda e: demo_errors.append(f"demo pageerror: {e}"))
            page.on("response", lambda r: demo_errors.append(f"demo HTTP {r.status} {r.url}") if r.status >= 400 else None)

            # 1. Home (Page 1 -> 10 cards) & Page 2 (-> 2 cards) + active menu + subpath prefix
            resp = page.goto(base + sub + "/", wait_until="networkidle")
            assert resp.status == 200, f"demoSite home returned {resp.status}"
            home_info = page.evaluate("""(sub) => {
                const nav = Array.from(document.querySelectorAll('.side-nav > a')).map(a => ({
                    text: a.textContent.trim(),
                    href: a.getAttribute('href'),
                    active: a.classList.contains('is-active')
                }));
                const brandImg = document.querySelector('.brand-mark-link img');
                const fav = document.querySelector('link[rel="icon"]');
                const cards = document.querySelectorAll('.gallery-archive .post-item').length;
                const features = document.querySelectorAll('.gallery-feature').length;
                const rss = document.querySelector('.sidebar-socials a[data-social="rss"]');
                return {
                    nav,
                    brandSrc: brandImg ? brandImg.getAttribute('src') : '',
                    brandOk: brandImg ? (brandImg.complete && brandImg.naturalWidth > 0) : false,
                    favHref: fav ? fav.getAttribute('href') : '',
                    cards,
                    features,
                    rssHref: rss ? rss.getAttribute('href') : ''
                };
            }""", sub)
            assert len(home_info["nav"]) == 5, f"demoSite expected 5 nav items: {home_info}"
            assert all(n["href"].startswith(sub + "/") for n in home_info["nav"]), f"demoSite nav missing subpath prefix: {home_info['nav']}"
            assert [n["text"] for n in home_info["nav"] if n["active"]] == ["Home"], f"demoSite Home not active: {home_info['nav']}"
            assert home_info["brandSrc"].startswith(sub + "/") and home_info["brandOk"], f"demoSite brand logo failed: {home_info}"
            assert home_info["favHref"].startswith(sub + "/"), f"demoSite favicon missing subpath: {home_info}"
            assert home_info["rssHref"].startswith(sub + "/"), f"demoSite RSS missing subpath: {home_info}"
            assert home_info["cards"] == 10 and home_info["features"] == 0, f"demoSite page 1 expected 10 cards & 0 feature: {home_info}"
            if screenshots_dir:
                page.screenshot(path=os.path.join(screenshots_dir, "proof-07-demosite-subpath-home.png"))

            # Page 2
            resp = page.goto(base + sub + "/page/2/", wait_until="networkidle")
            assert resp.status == 200
            p2_cards = page.locator(".gallery-archive .post-item").count()
            assert p2_cards == 2, f"demoSite page 2 expected 2 cards, got {p2_cards}"

            # 2. Subpath year jump from Home -> /hugo-theme-yearweave/posts/#posts-2024
            page.goto(base + sub + "/", wait_until="networkidle")
            with page.expect_navigation(wait_until="networkidle"):
                page.click('.rail-years a[href$="#posts-2024"]')
            page.wait_for_timeout(300)
            assert (sub + "/posts/#posts-2024") in page.url, f"demoSite year jump wrong URL: {page.url}"
            sec_2024_open = page.evaluate("!document.querySelector('.year-section[data-year=\"2024\"]').classList.contains('is-collapsed')")
            assert sec_2024_open, "demoSite 2024 section not expanded after year jump"

            # 3. Subpath Search & Tag Link
            page.goto(base + sub + "/search/", wait_until="networkidle")
            page.fill("#search-input", "KaTeX")
            page.wait_for_timeout(450)
            res_count = page.locator(".search-result-item").count()
            assert res_count >= 1, f"demoSite search 'KaTeX' returned {res_count}"
            res_href = page.locator(".search-result-title").first.get_attribute("href")
            assert res_href.startswith(sub + "/posts/"), f"demoSite search permalink missing subpath: {res_href}"
            tag_href = page.locator(".search-result-tag").first.get_attribute("href")
            assert tag_href.startswith(sub + "/tags/"), f"demoSite search tag link missing subpath: {tag_href}"
            assert page.goto(base + tag_href, wait_until="networkidle").status == 200

            # 4. Subpath Code+Tabs & KaTeX Math & Categories & Tags & About & Random Article
            for route in [
                sub + "/posts/code-blocks-and-tabs/",
                sub + "/posts/math-and-katex-showcase/",
                sub + "/categories/",
                sub + "/tags/",
                sub + "/about/",
            ]:
                assert page.goto(base + route, wait_until="networkidle").status == 200, f"demoSite route failed: {route}"

            page.goto(base + sub + "/posts/math-and-katex-showcase/", wait_until="networkidle")
            assert page.locator(".katex").count() > 0, "demoSite KaTeX failed to render"

            page.goto(base + sub + "/posts/code-blocks-and-tabs/", wait_until="networkidle")
            assert page.locator(".copy-button").count() > 0, "demoSite copy buttons missing"
            tabs_count = page.locator(".tabs .tab").count()
            assert tabs_count == 3, f"demoSite expected 3 tabs, got {tabs_count}"
            page.locator(".tabs .tab").nth(1).click()
            page.wait_for_timeout(120)
            assert page.locator(".tabs .tab").nth(1).evaluate("el => el.classList.contains('active')"), "demoSite tab switch failed"

            page.goto(base + sub + "/", wait_until="networkidle")
            with page.expect_navigation(wait_until="networkidle"):
                page.click("#random-post-btn")
            assert (sub + "/posts/") in page.url, f"demoSite random article missing subpath: {page.url}"

            browser.close()
    finally:
        httpd.shutdown()

    if demo_errors:
        print("DEMO SUBPATH FAILURES DETECTED:", file=sys.stderr)
        for e in demo_errors:
            print("  -", e, file=sys.stderr)
        sys.exit(1)
    print("  [PASS] demoSite subpath (/hugo-theme-yearweave/) verified: 12 posts, 10+2 pagination, year-jump, search, tabs, KaTeX, random article, 0 errors.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--build-dir", required=True)
    parser.add_argument("--repo-root", required=True)
    parser.add_argument("--demo-root", default=None)
    parser.add_argument("--screenshots", default=None)
    args = parser.parse_args()
    run_suite(args.build_dir, args.repo_root, args.screenshots or None)
    if args.demo_root:
        verify_demo_subpath(args.demo_root, args.screenshots or None)


if __name__ == "__main__":
    main()
