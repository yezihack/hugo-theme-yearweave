param(
    [string]$ScreenshotsDir = ""
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot

Write-Host "==> [1/4] L1/L2 Static Template & HTML Hygiene Gate" -ForegroundColor Cyan

# Rule 1: Ban <base href=...> in layouts (breaks static preview, relative fetch, and #anchors)
$baseTag = Select-String -Path "$Root\layouts\**\*.html" -Pattern '<base\s+href=' -ErrorAction SilentlyContinue
if ($baseTag) {
    throw "Forbidden <base href=...> found in templates (breaks local previews & anchor links):`n$($baseTag -join "`n")"
}

# Rule 2: Ban invalid Go reference time "2001-02-03"
$badTime = Select-String -Path "$Root\layouts\**\*.html" -Pattern '2001-02-03' -ErrorAction SilentlyContinue
if ($badTime) {
    throw "Invalid Go time format '2001-02-03' found (must use 2006-01-02):`n$($badTime -join "`n")"
}

# Rule 3: Ensure search data-tag-base has trailing slash
$badTagBase = Select-String -Path "$Root\layouts\search\list.html" -Pattern 'data-tag-base="\{\{\s*relURL\s+"tags"\s*\}\}"' -ErrorAction SilentlyContinue
if ($badTagBase) {
    throw "layouts/search/list.html data-tag-base must include trailing slash ('tags/'):`n$($badTagBase -join "`n")"
}

# Rule 4: Ensure pagination <nav> is properly closed
$pagContent = Get-Content -Raw "$Root\layouts\partials\pagination.html"
if (($pagContent -match '<nav\b') -and -not ($pagContent -match '</nav>')) {
    throw "Unclosed <nav> tag in layouts/partials/pagination.html"
}

# Rule 5: Ensure bundled katex.css points to ../katex/fonts/ (not broken fonts/)
$badKatex = Select-String -Path "$Root\assets\css\lib\katex.css" -Pattern 'url\(fonts/KaTeX_' -ErrorAction SilentlyContinue
if ($badKatex) {
    throw "Broken relative KaTeX font URL found in assets/css/lib/katex.css (must use ../katex/fonts/)"
}

# Rule 6: Ensure deprecated circular floating-menu stays completely removed
$badFloat = Select-String -Path "$Root\layouts\**\*.html","$Root\assets\css\*.css" -Pattern 'floating-menu|floatingBtn' -ErrorAction SilentlyContinue
if ($badFloat) {
    throw "Deprecated floating-menu reference found (must remain deleted):`n$($badFloat -join "`n")"
}

# Rule 7: Ensure trilingual READMEs (EN/ZH/JA) exist, cross-link each other, include Hugo quick start,
# and satisfy Hugo Themes registry requirements (root hugo.toml + absolute raw image URLs in README.md)
if (-not (Test-Path "$Root\hugo.toml")) {
    throw "Missing root hugo.toml declaring [module.hugoVersion] (required by themes.gohugo.io)"
}
foreach ($doc in @("README.md", "README.cn.md", "README.ja.md")) {
    $docPath = Join-Path $Root $doc
    if (-not (Test-Path $docPath)) { throw "Missing required documentation file: $doc" }
    $docText = Get-Content -Raw -Encoding UTF8 $docPath
    foreach ($link in @("README.md", "README.cn.md", "README.ja.md", "hugo new site", "https://raw.githubusercontent.com/yezihack/hugo-theme-yearweave/main/images/screenshot.png")) {
        if (-not $docText.Contains($link)) {
            throw "$doc is missing required reference: $link"
        }
    }
}

# Rule 8: Ensure subpath-safe URLs (no leading '/' passed to relURL or CSS url())
$layoutFiles = Get-ChildItem "$Root\layouts" -Recurse -File
$badRelUrl = $layoutFiles | Select-String -Pattern 'relURL\s*"/|"/[^"]*"\s*\|\s*relURL' -ErrorAction SilentlyContinue
if ($badRelUrl) {
    throw "Root-leading path passed to relURL breaks GitHub Pages subpath deployments:`n$($badRelUrl -join "`n")"
}
$cssFiles = Get-ChildItem "$Root\assets\css" -Recurse -File
$badCssUrl = $cssFiles | Select-String -Pattern 'url\(["'']?/' -ErrorAction SilentlyContinue
if ($badCssUrl) {
    throw "Root-leading CSS url('/...') breaks GitHub Pages subpath deployments (use '../...'):`n$($badCssUrl -join "`n")"
}
if (-not (Test-Path "$Root\.github\workflows\pages.yml")) {
    throw "Missing GitHub Pages workflow: .github/workflows/pages.yml"
}
if (-not (Test-Path "$Root\demoSite\hugo.toml")) {
    throw "Missing GitHub Pages demo site config: demoSite/hugo.toml"
}

Write-Host "    Template hygiene checks passed." -ForegroundColor Green

Write-Host "==> [2/4] L2 JavaScript Syntax Gate (node --check)" -ForegroundColor Cyan
$jsFiles = Get-ChildItem "$Root\assets\js" -Filter "*.js" -File
foreach ($f in $jsFiles) {
    & node --check $f.FullName
    if ($LASTEXITCODE -ne 0) {
        throw "JavaScript syntax check failed for $($f.FullName)"
    }
}
Write-Host "    Checked $($jsFiles.Count) theme JS files: 0 syntax errors." -ForegroundColor Green

Write-Host "==> [3/4] L2 Hugo Build Gate (0 errors, 0 warnings)" -ForegroundColor Cyan
$tmpBuild = Join-Path ([System.IO.Path]::GetTempPath()) ("yearweave-check-" + [guid]::NewGuid().ToString("N").Substring(0, 8))
$tmpDemoRoot = Join-Path ([System.IO.Path]::GetTempPath()) ("yearweave-demo-" + [guid]::NewGuid().ToString("N").Substring(0, 8))
$ThemesDir = Split-Path -Parent $Root
$ThemeName = Split-Path -Leaf $Root
try {
    $hugoOut = & hugo --noBuildLock --themesDir $ThemesDir --theme $ThemeName -s "$Root\exampleSite" -d $tmpBuild 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) {
        throw "Hugo build (exampleSite) failed:`n$hugoOut"
    }
    if ($hugoOut -match '(?m)^\s*WARN\b') {
        throw "Hugo build (exampleSite) emitted warnings (must be 0 warnings):`n$hugoOut"
    }

    $demoOutDir = Join-Path $tmpDemoRoot "hugo-theme-yearweave"
    $demoOut = & hugo --noBuildLock --gc --minify --themesDir $ThemesDir --theme $ThemeName -s "$Root\demoSite" -d $demoOutDir --baseURL "https://yezihack.github.io/hugo-theme-yearweave/" 2>&1 | Out-String
    if ($LASTEXITCODE -ne 0) {
        throw "Hugo build (demoSite subpath) failed:`n$demoOut"
    }
    if ($demoOut -match '(?m)^\s*WARN\b') {
        throw "Hugo build (demoSite subpath) emitted warnings (must be 0 warnings):`n$demoOut"
    }
    Write-Host "    Hugo build succeeded cleanly for exampleSite & demoSite (subpath) with 0 errors and 0 warnings." -ForegroundColor Green

    Write-Host "==> [4/4] L3 Live Runtime & Regression Proof (Playwright)" -ForegroundColor Cyan
    $pyArgs = @("$Root\scripts\verify_e2e.py", "--build-dir", $tmpBuild, "--demo-root", $tmpDemoRoot, "--repo-root", $Root)
    if ($ScreenshotsDir -ne "") {
        $pyArgs += @("--screenshots", $ScreenshotsDir)
    }
    & python @pyArgs
    if ($LASTEXITCODE -ne 0) {
        throw "Playwright L3 verification failed!"
    }
} finally {
    if (Test-Path $tmpBuild) {
        Remove-Item -Recurse -Force $tmpBuild -ErrorAction SilentlyContinue
    }
    if (Test-Path $tmpDemoRoot) {
        Remove-Item -Recurse -Force $tmpDemoRoot -ErrorAction SilentlyContinue
    }
}

Write-Host "`nALL L1-L3 GATES PASSED!" -ForegroundColor Green
