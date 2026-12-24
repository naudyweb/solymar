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
| Pine | `#006434` | Hero `h1`, inline links, icons. Never a button fill |
| Marigold | `#FCBD1C` | Booking surfaces and accent tags. Never text |
| Morning Sky | `#A6DFFF` | Accent panels: "about us" and "why choose us" |
| Ember | `#DD5000` | Promotional links only. No promotions today, so it has no CSS token yet |
| Snow | `#FFFFFF` | Containers over Paper, form fields |

Roles in CSS, light and dark:

```yaml
tokens:                        # light      dark
  surface:                     ["#F7F0E1", "#23212C"]
  surface-container:           ["#FFFFFF", "#322E38"]   # cards, panels, FAQ items
  surface-container-low:       ["#FFFFFF", "#3E3943"]   # overlays: menu, photo captions, mobile bar, fields
  on-surface:                  ["#23212C", "#F7F0E1"]
  on-surface-variant:          ["#55525E", "#CFC7BA"]   # secondary text
  primary:                     ["#006434", "#7FD3A4"]   # Pine
  secondary-container:         ["#A6DFFF", "#1F3D4D"]   # Morning Sky
  tertiary:                    ["#FCBD1C", "#FCBD1C"]   # Marigold
  action:                      ["#23212C", "#F7F0E1"]   # button fill
  on-action:                   ["#FFFFFF", "#23212C"]   # button text
```

The `marigold` utility paints a booking block and redefines the tokens inside it, so its text is Charcoal, its fields Snow and its buttons Charcoal in both themes.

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

The first three are responsive on their own: do not add `md:` size variants. Meta labels are `text-xs uppercase tracking-meta` (0.44px) and exist only where the content already has a category.

## Layout

- Content container: 1280px. Bands are separated by 80px on mobile and 96–112px on desktop.
- Titles are left-aligned. No divider lines and no alternating dark bands.
- Depth comes from layers: Snow over Paper, Marigold over Paper, 1px Charcoal outlines.

## Shapes

| Radius | Use |
|--------|-----|
| 12px `rounded-chip` | Fields, chips, photo captions |
| 20px `rounded-card` | Photos, cards, action buttons, small panels |
| 40px `rounded-hero` | Hero photos, booking bar and full-width panels on desktop (20px on mobile) |
| 99px `rounded-full` | Outlined pills, steppers, floating button |

Never use 0–8px corners on visible elements.

## Components

- **Action button:** `bg-action text-on-action rounded-card hover:bg-action/85`. Every booking button has the same label ("Reservar por WhatsApp" / "Book on WhatsApp").
- **Pill:** `rounded-full border border-on-surface`; hover swaps Paper and Charcoal.
- **Booking bar (`#reservar`):** `marigold` block right after the tour hero. Desktop: name, surname, date and option in one row, passengers, children and return below, then total, taxes and button. Mobile: one column with the summary and button last. Without JS it shows the direct WhatsApp button.
- **Card:** photo in an `overflow-hidden` frame, text on the canvas below it, no card chrome.
- **FAQ item:** Snow `rounded-card` panel with a 12px gap to the next.

## Motion

Only `transform`, `opacity` and colors move, and everything sits behind `prefers-reduced-motion`.

| Effect | Timing |
|--------|--------|
| Hover | 180ms `cubic-bezier(0.2, 0, 0, 1)` (Tailwind's default transition here) |
| Photo zoom | 500ms `cubic-bezier(0.16, 1, 0.3, 1)`, `ease-out-soft` |
| Hero text (`rise-in`) | 650ms, same curve, staggered with `--i` |
| Cards and panels (`reveal`) | Same movement tied to scroll with `animation-timeline: view()` |
| Hero photo | Slow parallax tied to scroll, on `.hero-slider` |

Browsers without scroll-driven animations show the content in place.

## Voice

Warm, trustworthy, local. Sentence-case headlines, transparent prices in soles with `tabular-nums`, booking through WhatsApp.

## Don't

- No shadows.
- No Marigold, Ember or Morning Sky as text color.
- No Pine button fills.
- No new eyebrow labels above titles.
- Do not recolor the logo file; in dark mode it sits on a Paper pill.
