---
name: verify-app
description: Build exampleSite with Hugo and run live desktop + mobile Playwright E2E and screenshot proofs.
---

1. Run the single-command L1–L3 gate (with optional screenshot output directory):
   ```powershell
   ./scripts/check.ps1 -ScreenshotsDir "<artifact-or-temp-dir>"
   ```
2. Confirm exit code `0` with:
   - 0 Hugo build errors and 0 `WARN` lines.
   - 0 JS syntax errors (`node --check`) and 0 browser console/page errors.
   - 0 HTTP 4xx/5xx responses under static-preview hosting (without rewriting `baseURL`).
   - Zero icon jump (`|dx| <= 0.5px`, `|dy| <= 0.5px`) on sidebar Search/Random hover & active states in dark & light themes.
   - All `exampleSite/hugo.toml` menu items rendered in order across every page and visible on `1280x720` and `390x844`.
   - Homepage right-rail year click navigates to `/posts/#posts-YYYY`, expands the year, and scrolls to it.
   - Zero horizontal overflow (`scrollWidth <= innerWidth + 2`) on Desktop and Mobile (`390x844`).
3. Visually inspect captured desktop & mobile screenshots before reporting done.
