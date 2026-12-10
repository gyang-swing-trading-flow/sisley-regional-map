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
- **View-Adaptive KPI Strip:** Positioned directly below the map, 4 cards per view with large slanted, edge-cropped watermark line icons, active ring highlight (`.is-active`), subtle amethyst spotlight (`.is-spotlight` + `Ready to add` pill on Peer Radar's `New B2B Discoveries` card so the eye lands there immediately), and tap-again toggle-off behavior.
- **No Duplicate Filter Bars & Desktop Smart Compact Dual-Dock (`.sticky-view-bar`, `.sticky-filter-dock`, `>= 961px`):** Above the map show only `View` (4 responsive tabs: `Market Potential | Target Partners | Peer Radar | Store Map`, compacting cleanly to `Markets | Partners | Peers | Stores` at `<= 720px`) lifted into `#stickyViewBar` directly under `.main`, seamlessly joined above `.map-card` (`Zoom` + Store Map `Search`/`Filter`). All Market Potential, Target Partners, and Peer Radar filters live once in their own control bar below the KPI strip. On desktop (`>= 961px`), `#stickyViewBar` pins at `top: 0` (`z-index: 620`, height measured via `ResizeObserver` into `--sticky-view-h`), and once scrolled past the view's filter bar, `#stickyFilterDock` (`z-index: 610`, `top: var(--sticky-view-h)`, `height: 0; overflow: visible;` for zero scroll jump) reveals a frosted 1-row bar with dismissible active filter pills, `Reset All`, `▾ Filters` in-place popover, and `↑ Map` jump button. `.map-wrap` uses `isolation: isolate; z-index: 1;` so Leaflet's internal `z-index: 800` controls never paint over the sticky bars. Mobile (`<= 960px`) stays unpinned.
- **Peer Radar View (`#sec-peers`) & Cross-View Overlap Pills:** Uses unified `.adv-details` accordion for the **Territory x Peer Brand Coverage Matrix** (open on desktop `> 720px`, collapsed on phones) with sticky first column, emerald `Golden Door` badges (`.peer-status-badge.golden`), violet `New Discovery` badges, blue `Active Sisley` badges, brand color-dot pills (`.peer-brand-pill`, plus blue-tinted `.peer-brand-pill.is-sisley` `Sisley Paris` pill placed right beside overlapping peers in Peer Radar popups/cards/tooltips, Store Map popups/rows, and Target Partner popups/cards), a combinable `Sisley + Peer Overlap` focus chip, and 1-click `.peer-promote-btn` promotion into Target Partners.
- **Target Discovery Strip & B2B Intel Row (`.hunt-presets-bar`, `.group-rollup-details`, `.partner-intel-row`):** Always-visible 1-click Hunt Presets sit above the collapsible filter bar in Target Partners (`Call First: Peer-Proven Untapped`, `Open Prestige Slot`, `High-Traffic 5★ Spas`, `Multi-Door Groups`, `Duty-Free Hubs`), paired with a collapsed-by-default `.adv-details` **Multi-Door Operator Groups** roll-up table, compact wallet-tier/lineup pills (`.intel-pill.wallet-ultra`, `.slot-open`, `.slot-peer`, `.slot-house`), clickable `.intel-group-btn` tags, and `.partner-buyer-link` (`Find Buyer ↗`) LinkedIn shortcuts.
- **Private Contacts Vault UI (`.contact-vault-btn`, `.contact-card-box`, `.contact-avatar`, `#contactsVaultModalBackdrop`, `#contactEditModalBackdrop`):** Locked by default (`Unlock Contacts` button + subtle dashed `Contact` chip on cards, plus opt-in `.vault-remember-row` checkbox to stay unlocked on a personal device); when unlocked with passcode, reveals recessed `.contact-card-box` blocks inside cards & popups with a clickable `38x38px` circular `.contact-avatar` (`object-position: 50% 20%`, `referrerpolicy="no-referrer"`, automatic `onerror` fallback to gold-ringed initials/silhouette `.is-person` or muted building icon `.is-dept`), Owner/GM/Spa Director name, role, gold-tinted `mailto:` email & clickable alt-email chips, emerald `WhatsApp ↗` chip, mobile `tel:` chip, verification date, inline `Edit` button (with `54x54px` live photo preview, `Cmd+V` paste & upload `<canvas>` `96x96` compressor, and `Find Photo ↗`), primary `Done` close button once unlocked, and modal CSV Import/Export + Sheet Push (Cancel directly beside primary action per D-0028).
- **Workspace Profile Bar (`.profile-bar`):** Compact sidebar row (`Workspace Profile` `<select>` + `+` Add Profile + `Copy View Link` icon button) paired with `Reset Workspace View` inside `Advanced tools` so each user keeps an independent auto-restored configuration across refreshes.
- **Active Filter Visibility & Reset:** Active Search, Territory, and non-default Sort highlight with an accent border, inset left bar, tinted fill, a fixed-width `Reset (N)` button right beside Sort, and dismissible active filter pills visible even when mobile `Filters & Sort` is collapsed.
- **Controls Stay in Place (U-0013):** Interactive buttons, reset controls, counts, dropdowns, and the on-map `<- Back` pill reserve fixed widths and preserve `#map` viewport offset so repeated clicks never shift neighboring controls or scroll the page under the pointer.
- **Floating On-Map Return Pill (`.map-return-bar`):** Frosted glass pill anchored top-right inside `.map-wrap` (`z-index: 450`), hidden at the full regional map and shown automatically on Locate, Territory selection, subregion zoom, or manual pan/zoom.
- **Compact Google Rating Pill (`.g-rating-pill`):** Muted inline pill (`G * 4.7 · 1.3k`) wrapped cleanly inside `.partner-ratings-row` (`flex-wrap: wrap`), switching to crimson `.low` styling when rating `< 4.0` with `>= 20` reviews. Never rendered as a third 5-star row.
- **Structured Visual Tooltip Trio (`.app-tooltip`):** Custom visual cards (`.tip-g-grid`, `.tip-g-card`, `.tip-rows`) for all 3 partner rating signals, matching light/dark theme tokens and supporting both desktop hover/focus and mobile tap-to-toggle:
  1. `Fit` (`.fit-rating-group`): 5-segment commercial fit bar, Market Context card (`Index`, `Untapped` vs `Active` 4/5 cap), and What it means / How to use / Limits.
  2. `My Pick` (`.pick-rating-group`): 5-segment rose rating bar, live Outreach Stage + sync badge, recessed box with the user's live field notes, saved Phone/Website/Address, and dynamic heart-hover action hint.
  3. `G` (`.g-rating-pill`): 0-5 Guest Score bar with 4.0 tick, 4-bar Traffic Proxy meter, and What it means / How to use / Limits.
- **Modal Quick Lookup & Custom Combobox (`.quick-lookup-box`, `.suggest-list`):** Top Quick Lookup search bar + Territory/Country combobox with truthful 3-state API key pill (`Connect Google Places` / `Google Places live` / `Key invalid · Fix`) and browser personal autofill suppression (`autocomplete="new-password"`, `data-lpignore="true"`, non-personal `atlas_*` field names).
- **Cancel Beside Confirm (D-0028):** Every modal places Cancel directly beside Save/Confirm/Delete.
- **No `vh` CSS units:** Use explicit pixel heights (`#map { height: 520px; }` desktop, `400px` tablet, `340px` at `<= 720px`) for deterministic rendering and preview reliability.
