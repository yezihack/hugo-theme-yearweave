# hugo-theme-yearweave — Engineering Contract

## Architecture
- Hugo static theme (`layouts/`, `assets/css/`, `assets/js/`, `static/`) verified against `exampleSite/`.
- All theme links and asset URLs MUST work with relative paths (`relURL` / `.RelPermalink`) without `<base href>`.
- Sidebar interactive rows (`.sidebar-search-box`, `.sidebar-random-box`, `.side-nav > a`) MUST stay zero-shift on `:hover`, `:focus`, and `:active` in both dark and light themes.

## Hard Mechanical Gates (Run Before Claiming Done)
- Full L1–L3 gate (template hygiene + JS syntax + zero-warning Hugo build + Playwright E2E):
  ```powershell
  ./scripts/check.ps1
  ```
- Visual proof verification workflow: `.agents/skills/verify-app/SKILL.md`

## Invariants
1. Zero Hugo `WARN`/`ERROR`, zero JS syntax/runtime errors, zero HTTP 4xx/5xx on local static previews.
2. Every non-trivial bug fix MUST add a permanent check in `scripts/check.ps1` or `scripts/verify_e2e.py`.
3. Never claim a UI or navigation fix complete without running `./scripts/check.ps1` and inspecting live proof.
