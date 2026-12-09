---
name: "TekNova Design System"
description: "Clean, conversational SaaS design system for TekNova's resume analyzer, skill gap detector, job recommendation engine, and AI career assistant."
---

## Overview

TekNova is a modern, trustworthy AI career and resume intelligence platform inspired by clean conversational workspaces. The interface balances spacious, distraction-free AI chat clarity with structured, scannable career analytics. Designed for job seekers, engineers, analysts, and career switchers, the UI evokes clarity, confidence, and momentum—never visual clutter.

- **Style:** Corporate / Modern Minimalism — crisp white and cool light-slate surfaces, deep navy authority, soft purple AI intelligence cues, and light blue interactive accents.
- **Hierarchy:** Fixed collapsible navigation rail paired with a generous central workspace, clear typographic scale, and subtle elevation.

## Colors

The palette anchors on **Deep Navy Blue** (`primary`) for authority and primary actions, **Soft Purple** (`secondary`) for AI intelligence and skill-bridge insights, and **Light Blue** (`accent`) for interactive highlights and focus states, set against **White / Very Light Grey** surfaces and **Dark Charcoal** text. Semantic **Soft Green** (`success`) and **Soft Orange** (`warning`) are reserved strictly for skill-match status, ATS readiness, and missing-skill indicators.

```yaml
colors:
  accent: "#38BDF8"
  on-accent: "#001E2C"
  accent-container: "#E3F3FF"
  on-accent-container: "#004C69"
  light:
    primary: "#14213D"
    on-primary: "#FFFFFF"
    primary-container: "#D9E2FF"
    on-primary-container: "#0D1B36"
    secondary: "#5427E6"
    on-secondary: "#FFFFFF"
    secondary-container: "#E5DEFF"
    on-secondary-container: "#1B0063"
    tertiary: "#00668A"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#C4E7FF"
    on-tertiary-container: "#001E2C"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#F8FAFC"
    on-background: "#1E293B"
    surface: "#FFFFFF"
    surface-dim: "#E2E8F0"
    surface-bright: "#FFFFFF"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F8FAFC"
    surface-container: "#F1F5F9"
    surface-container-high: "#E2E8F0"
    surface-container-highest: "#CBD5E1"
    on-surface: "#1E293B"
    surface-variant: "#F1F5F9"
    on-surface-variant: "#475569"
    outline: "#64748B"
    outline-variant: "#E2E8F0"
    inverse-surface: "#14213D"
    inverse-on-surface: "#F8FAFC"
    inverse-primary: "#B9C6EA"
    shadow: "#0F172A"
    scrim: "#0F172A"
    success: "#16A34A"
    on-success: "#272727"
    success-container: "#DCFCE7"
    on-success-container: "#14532D"
    warning: "#EA580C"
    on-warning: "#212121"
    warning-container: "#FFEDD5"
    on-warning-container: "#7C2D12"
```

## Typography

SkillBridge AI pairs **Mulish** for crisp, approachable geometric headlines with **Instrument Sans** for highly legible UI controls, tables, and conversational AI responses, and **Source Code Pro** for ATS scores, percentages, and technical skill tags.

```yaml
typography:
  display-lg:
    fontFamily: "Mulish"
    fontSize: 40px
    fontWeight: 800
    lineHeight: 46px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Mulish"
    fontSize: 28px
    fontWeight: 800
    lineHeight: 34px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Mulish"
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: -0.25px
  headline-lg-mobile:
    fontFamily: "Mulish"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: -0.2px
  headline-md:
    fontFamily: "Mulish"
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
    letterSpacing: -0.15px
  headline-sm:
    fontFamily: "Mulish"
    fontSize: 20px
    fontWeight: 700
    lineHeight: 28px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Instrument Sans"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: 0px
  title-md:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  title-sm:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Instrument Sans"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-md:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0.1px
  label-lg:
    fontFamily: "Instrument Sans"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Instrument Sans"
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Instrument Sans"
    fontSize: 11px
    fontWeight: 600
    lineHeight: 14px
    letterSpacing: 0.3px
  mono-md:
    fontFamily: "Source Code Pro"
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0px
```

## Layout & Spacing

Desktop screens use a persistent collapsible `260px` left navigation rail paired with a fluid central workspace (`max-w-5xl` for conversational chat and `max-w-6xl` for the one-page resume analysis dashboard). Mobile screens (`390px`) collapse the sidebar into a slide-over drawer with a clean top bar, single-column stacked cards, and touch-friendly `44px+` interactive targets. All spacing adheres to a strict `4px` / `8px` grid.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 40px
  page-margin: 24px
```

## Elevation & Depth

Hierarchy relies on tonal surface stepping (`surface-container-low` `#F8FAFC` page canvas, `surface` `#FFFFFF` elevated cards) paired with crisp `1px` `outline-variant` (`#E2E8F0`) borders and subtle ambient shadows (`shadow-sm`) on primary interactive cards and floating chat composers. No heavy drop shadows, no neon glows, and no excessive gradients.

## Shapes

Rounded, approachable SaaS geometry: `16px` (`rounded-lg`) for dashboard cards, chat composer, and upload dropzones; `12px` (`rounded-md`) for sidebar items, inputs, and job cards; `8px` (`rounded`) for buttons; and `9999px` (`rounded-full`) for skill chips, status badges, and avatars.

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Interactions are crisp and immediate. Hover states, sidebar collapse, and tab switches resolve within `150ms` using `ease-out`, while mobile drawers and modal panels enter over `250ms` with smooth deceleration. Only `transform`, `opacity`, and color properties are animated.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 250ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 150ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone:** Encouraging, analytical, and direct—like a sharp career mentor. Avoids hype and buzzwords.
- **Capitalisation:** Sentence case for headings, prompts, and descriptions; concise Title Case for primary navigation items and metric card labels.
- **Actions:** Verb-first labels (`Analyze Resume`, `Download Report`, `Apply Now`, `Improve My Resume`, `Save Changes`).
- **Numbers:** Tabular numerals (`tabular-nums`) for all ATS scores, match percentages, and skill counts.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Badge** → `@components/badge.html` — `badge-numeric`, `badge-dot`
- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
