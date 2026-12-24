---
name: "SolyMar Paracas — Editorial Coastal Journal"
description: "Warm cream paper editorial design system for SolyMar Paracas: light neo-grotesque typography, Pine and Marigold accents, flat layering and quiet coastal motion."
---

# SolyMar Paracas — Editorial Coastal Journal

## Overview

A coastal travel journal printed on warm paper. The canvas is Paper from header to footer, text is Charcoal, Pine marks the brand, and Marigold marks the place where you book. Type is Inter at weight 300 with tight tracking. Corners are generous, surfaces are flat, and there are no shadows. The tokens live in `src/input.css`; use them instead of raw hex.

## Colors

| Name | Light | Role |
|------|-------|------|
| Paper | `#F7F0E1` | Dominant canvas on every page, header and footer included |
| Charcoal | `#23212C` | Ink, action button fill, pill outlines |
| Pine | `#006434` | Inline links, icons and card meta labels. Never a button fill |
| Marigold | `#FCBD1C` | Booking surfaces and accent tags. Never text |
| Morning Sky | `#A6DFFF` | Accent surfaces such as the notice strip |
| Ember | `#DD5000` | Promotional links only. No promotions today, so it has no CSS token yet |
| Snow | `#FFFFFF` | Containers over Paper, form fields |

Roles in CSS, light and dark:

```yaml
tokens:                        # light      dark
  surface:                     ["#F7F0E1", "#23212C"]
  surface-container:           ["#FFFFFF", "#322E38"]   # cards, panels, FAQ items
  surface-container-low:       ["#FFFFFF", "#3E3943"]   # overlays: menu, mobile bar, fields
  on-surface:                  ["#23212C", "#F7F0E1"]
  on-surface-variant:          ["#55525E", "#CFC7BA"]   # secondary text
  primary:                     ["#006434", "#7FD3A4"]   # Pine
  secondary-container:         ["#A6DFFF", "#1F3D4D"]   # Morning Sky
  tertiary:                    ["#FCBD1C", "#FCBD1C"]   # Marigold
  action:                      ["#23212C", "#F7F0E1"]   # button fill
  on-action:                   ["#FFFFFF", "#23212C"]   # button text
```

The `on-photo` utility does the same for text over a photo: light ink and a Snow button in both themes. It always goes with a `photo-scrim` layer behind the text, and the text block starts at `pt-28` or more so it clears the 7rem fade. The scrim keeps white text at AA over any photo.

The `marigold` utility paints a booking block and redefines the tokens inside it, so its text and buttons are Charcoal in both themes.

All text meets WCAG AA (4.5:1) in both themes.

## Typography

Inter (self-hosted, `css/fonts/`). Titles use `font-display` (weight 300) plus a size utility; body is 400; `<strong>` is 500.

| Utility | Desktop | Mobile (< 768px) | Use |
|---------|---------|------------------|-----|
| `text-display-lg` | 56px / 0.95 / -0.02em | 32px / 1.0 | Hero `h1` |
| `text-display` | 40px / 0.95 / -0.02em | 28px / 1.05 / -0.015em | Section titles, article `h1`, booking total |
| `text-heading-lg` | 36px / 1.0 / -0.02em | 26px / 1.08 | Tour and article section titles |
| `text-heading` | 28px / 1.07 / -0.015em | same | Large card titles |
| `text-heading-sm` | 22px / 1.15 / -0.015em | same | Card titles |
| `text-subheading` | 18px / 1.22 / -0.01em | same | Leads and list titles, weight 300 |
| `text-base` | 16px; `leading-relaxed` is 1.5 | same | Body copy |
| `text-sm` / `text-xs` | 14px / 12px | same | Secondary text / meta |

The first three are responsive on their own: do not add `md:` size variants. Meta labels are `text-xs uppercase tracking-meta` (0.44px): hero badges, booking field labels and the Pine "Experiencia NN · Category" line of the tour cards.

## Layout

- Content container: 1280px. Bands are separated by 80px on mobile and 96px on desktop.
- Titles are left-aligned. No divider lines between sections and no alternating dark bands. Only the booking bar has rules: field underlines and thin column separators.
- Card grids are 1, 2 and 3 columns and never leave a hole: see `fill-row` and `fill-card` below.
- Depth comes from layers: Snow over Paper, Marigold over Paper, 1px Charcoal outlines.

## Shapes

| Radius | Use |
|--------|-----|
| 12px `rounded-chip` | Small notes inside a panel |
| 20px `rounded-card` | Photos, cards, small panels |
| 40px `rounded-hero` | Hero photos and booking bar; other full-width panels only on desktop (20px on mobile) |
| 99px `--radius-btn` | Buttons, filters, badges, steppers, floating button |

Never use 0–8px corners on visible elements.

## Components

- **Button:** `btn` (Charcoal fill), `btn btn-outline` (secondary, inverts on hover), plus `btn-sm` in cards, header and filters. Shape and heights come from `--radius-btn`, `--btn-h` (52px) and `--btn-h-sm` (44px) in `src/input.css`; colors come from the `action` tokens, so it adapts inside `marigold`, `on-photo` and dark mode. Every booking button has the same label ("Reservar por WhatsApp" / "Book on WhatsApp").
- **Building blocks:** `section`, `gutter` and `wrap` (layout), `panel`, `photo`, `field`, `link`, `meta`, `badge`, `price`, `card-foot`. All defined once in `src/input.css`.
- **Photo hero:** homepage, tours index and tour pages. One photo card across the 1280px container (40px radius) with the page's `.hero-slider`. Bottom left, over the scrim: only `h1`, subtitle and buttons. The homepage figures sit on the canvas under the search bar. On inner pages the breadcrumb sits on the canvas above the card.
- **Booking bar (`#reservar`):** `marigold` block that overlaps the bottom edge of the tour hero (24px, 64px on desktop). Fields are transparent with a Charcoal underline and uppercase meta labels. Desktop: name, surname, date and option in one row, passengers, children and return below, then total, taxes and button. Mobile: one column with the summary and button last. Without JS it shows the direct WhatsApp button.
- **Homepage search bar (`#buscar-tour`):** same Marigold surface and underlined fields, one row on desktop: experience, date, travellers and button. It opens the tour page with the form prefilled.
- **Price ticker:** homepage only, a Charcoal strip under the hero with the prices of the catalog (`ticker` utility). It has a pause button and stays still with reduced motion.
- **Tour card:** clean photo, nothing on top of it; below, on the canvas, the Pine meta line with a Marigold "Más reservado" badge on the two most booked tours (Islas Ballestas and Reserva Nacional), title, text, and the booking button with the price beside it (above it when it does not fit). The title link covers the whole card (`after:absolute after:inset-0`) and the WhatsApp link sits above it, so links are never nested. On desktop the first card of a catalog is wider and the last one is a full-row Snow panel with the photo on the left (`wide-panel` on the tours index; the homepage has its own grid utility, `catalog`).
- **Gapless grids:** `fill-row` stretches a card left alone in a two-column grid; `fill-card` also turns it into a `wide-panel`. Both ignore filtered-out cards.
- **Filter pills:** Todos (N) and one per category (`data-filter`, `js/home.js`). The active one is filled. Without JS they are not shown.
- **Snow card:** icon, title and text in a `bg-surface-container rounded-card` grid (highlights, what to bring, why choose us).
- **FAQ:** title on the left (sticky on desktop), Snow `rounded-card` panels on the right with a 12px gap.

## Motion

Only `transform`, `opacity` and colors move, and everything sits behind `prefers-reduced-motion`.

| Effect | Timing |
|--------|--------|
| Hover | 180ms `cubic-bezier(0.2, 0, 0, 1)` (Tailwind's default transition here) |
| Photo zoom | 500ms `cubic-bezier(0.16, 1, 0.3, 1)`, `ease-out-soft` |
| Hero text (`rise-in`) | 650ms, same curve, staggered with `--i` |
| Cards and panels (`reveal`) | Same movement tied to scroll with `animation-timeline: view()` |
| Price ticker | 60s linear loop, paused on hover or with its button |
| Page change | 180ms cross-fade (`@view-transition`), where supported |
| Hero photo | Slow parallax tied to scroll, on `.hero-slider` |

Browsers without scroll-driven animations show the content in place.

## Voice

Warm, trustworthy, local. Sentence-case headlines, transparent prices in soles with `tabular-nums`, booking through WhatsApp.

## Don't

- No text, price or badge over a card photo.
- No shadows.
- No Marigold, Ember or Morning Sky as text color.
- No Pine button fills.
- No new eyebrow labels above titles.
- Do not recolor the logo file; in dark mode it sits on a Paper pill.

## Tipografías

Autoalojadas y variables. Títulos (h1-h6, `font-display`) en **Bricolage Grotesque**: h1 750, h2 650, el resto 600. Texto en **Figtree**: 400 el cuerpo, 500 botones y menú, 600 etiquetas en mayúsculas y `strong`. No hay pesos finos (`font-light` vale 400). Esto sustituye lo que este documento diga sobre Inter.
