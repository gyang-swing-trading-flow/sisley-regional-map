# Sisley Atlas Alizés: Design System

## Typography (Hard Rule: Zero Serif Fonts)
- **Font stack:** `"Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif`.
- **Hard constraint:** Never introduce any serif font anywhere in CSS (`Georgia`, `Playfair Display`, `Cormorant`, `Times New Roman`, or generic `serif`).
- **Tabular numerals:** Every score, index, rank, KPI metric, and chip count uses `font-variant-numeric: tabular-nums`.

## Palette Tokens (`:root` in `index.html`)
Parameterized light and dark themes tailored to Parisian phyto-cosmetic luxury:

| Token | Light Mode (Warm Alabaster) | Dark Mode (Deep Obsidian) | Role |
| :--- | :--- | :--- | :--- |
| `--bg` | `#f8f7f4` | `#0d0f12` | Canvas background |
| `--surface` | `#ffffff` | `#15181d` | Cards, map frame, sidebar |
| `--surface-alt` | `#f2f0ea` | `#1d2128` | Chips, secondary buttons, controls |
| `--border` | `#e5e1d8` | `#272c35` | Hairline borders |
| `--text` | `#181715` | `#f4f3ef` | Primary text |
| `--text-muted` | `#5e5a52` | `#9da3ae` | Secondary labels & metadata |
| `--accent` | `#8a5d0e` | `#d8a244` | Champagne gold active accent (WCAG AA contrast) |
| `--c-official` | `#c4841d` | `#e2a73e` | Official boutiques/spas & MQ/GP benchmarks |
| `--c-retail` | `#0f8a65` | `#22b586` | Botanical emerald (Top Untapped Markets & Confirmed Retail) |
| `--c-dutyfree` | `#2563eb` | `#5fa0fa` | Airport Duty-Free & Active Markets |
| `--c-verify` | `#7c3aed` | `#a78bfa` | Call Ahead / Selective Niche |
| `--c-gap` | `#64748b` | `#94a3b8` | No-Store Gaps & Watchlist |

## Brand Lockup & Component Standards
- **Official SVG Logo:** Inline vector `#sisley-wordmark` (`137x40`) and `#sisley-monogram` (`25x24`) sourced from `sisley-paris.com`, rendered via `fill: currentColor`.
- **Sidebar brand lockup:** Official `sisley PARIS` wordmark, followed by `Sisley Atlas Alizés` in `--accent`, followed by subdued uppercase `Regional Retail Atlas`.
- **Unified Collapsibles:** Every collapsible (`Advanced tools`, `Customize scoring weights`, `Override pillar scores (optional)`, mobile `Filters & Sort`) shares `.adv-details` / `.mobile-filter-toggle`: left `16px` accent SVG line icon + right `18px` rotating SVG chevron. No raw Unicode triangles.
- **View-Adaptive KPI Strip:** Positioned directly below the map, 4 cards per view with large slanted, edge-cropped watermark line icons, active ring highlight (`.is-active`), and tap-again toggle-off behavior.
- **No Duplicate Filter Bars:** Above the map show only `View` + `Zoom` (plus `Search`/`Filter` in `Store Map`). All Market Potential and Target Partners filters live once in their own control bar below the KPI strip.
- **Active Filter Visibility & Reset:** Active Search, Territory, and non-default Sort highlight with an accent border, inset left bar, tinted fill, a fixed-width `Reset (N)` button right beside Sort, and dismissible active filter pills visible even when mobile `Filters & Sort` is collapsed.
- **Controls Stay in Place (U-0013):** Interactive buttons, reset controls, counts, and dropdowns reserve fixed widths so repeated clicks never shift neighboring controls under the pointer.
- **Cancel Beside Confirm (D-0028):** Every modal places Cancel directly beside Save/Confirm/Delete.
- **No `vh` CSS units:** Use explicit pixel heights (`#map { height: 500px; }` desktop, `340px` at `<= 720px`) for deterministic rendering and preview reliability.
