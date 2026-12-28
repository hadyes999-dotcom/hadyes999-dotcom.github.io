---
description: Four-Worlds visual direction and design system specification for Hady Yousef's Multidisciplinary Creative & Data Studio Portfolio (ELITE-v21).
---

# DESIGN.md — Four Distinct Worlds System

## Core Principle
One consistent portfolio architecture and navigation shell — **four visually distinct worlds**, so every discipline feels independently art-directed rather than generated from one recycled template.

## World A — Data & Business Intelligence (`#works`, `#data`, `#code`)
- **Atmosphere:** Executive precision, analytical authority, high-legibility dark-to-slate contrast.
- **Palette:**
  - Ground: `#0b0e14` (Ink) / `#112224` (Deep Teal band `#data`) / `#181426` (Deep Slate-Violet band `#code`)
  - Accents: `#1f7a72` (Teal — operational metrics), `#e8a33d` (Amber — KPI highlights), `#c47b3a` (Copper — structural rules)
  - Paper contrast: `#f2ecdf` (Warm Paper)
- **Typography:** Clean geometric sans for UI + monospace with `font-variant-numeric: tabular-nums` for KPI tables, SQL, and reconciliation checks.
- **Honesty Rules:**
  - Separate **real public datasets** (NYC 311, UCI Online Retail II, BLS JOLTS/CES) from **synthetic/demo datasets** clearly.
  - Never label a **Power BI-ready star schema** as a native `.pbix` dashboard.
  - Always show **median alongside mean** when skew exists, and disclose data-quality anomalies (e.g., 15 negative resolution durations, 4 unclassified due-date rows).

## World B — Graphic Design & Brand Identity (`#design`)
- **Atmosphere:** Editorial gallery — each brand lives in its own world.
- **Distinct Brand Directions (Zero Recycled Palettes):**
  - **Meridian:** Structured corporate modern (clean architectural grid, cool slate + crisp accents).
  - **Nour Atelier:** Luxury editorial hospitality (warm olive + terracotta + generous serif-like whitespace).
  - **Noqta «نقطة»:** Arabic social-first specialty coffee (warm roasted tones, bold RTL Arabic display typography «قهوة على مهلك»).
  - **Concept Series:** Independent visual worlds (Nova Coffee social campaign, City Journal editorial spread, Customer Journey infographic, Lumen perfume poster).

## World C — Executive Presentations (`#slides`)
- **Atmosphere:** Boardroom theatre — calm, authoritative, one clear message per slide.
- **Directions:**
  - Operations Review V3 / Retail & Workforce Review V3 (consulting action titles, evidence charts, decision close).
  - Atlas Consulting Arabic RTL Training Pitch (strict RTL layout, clean Arabic typography, unmodified exact digits).
- **QC:** No text overlap, no clipped Arabic glyphs, exact source-to-slide reconciliation.

## World D — Video & Motion Design (`#video`)
- **Atmosphere:** Screening room — dark neutral frame so films own the color space.
- **Active Films (Verified Native MP4, 720p H.264, HTTP Range streaming):**
  - Master Showreel: `53.62s` (`1280×720`, `7.13 MB`) — labeled **54 seconds** consistently across the entire site.
  - Meridian Data Motion V2: `20.0s` (`1280×720`, `1.17 MB`).
  - The Boardroom Film V2: `15.0s` (`1280×720`, `0.50 MB`).
  - Noqta Coffee Ad V4 Landscape: `15.0s` (`1280×720`, `1.00 MB`).
  - Noqta Coffee Ad V4 Vertical: `15.0s` (`720×1280`, `1.00 MB`).
- **Rule:** Real motion graphics and pacing throughout — no static-image Ken Burns hacks.

## Global Accessibility, RTL & Performance Standards
- **WCAG Contrast:** Maintain ≥ 4.5:1 for body text and ≥ 3:1 for large display headings.
- **Focus & Keyboard:** Visible `:focus-visible` outline (`2px solid #e8a33d`) on every interactive link, button, tab, and modal control.
- **Reduced Motion:** Respect `@media (prefers-reduced-motion: reduce)` across all scroll and ambient animations.
- **Media Delivery:** Serve **native binary images/MP4/XLSX/PPTX/ZIP** directly (no 1x1 GIF placeholders, no 404-on-load fallbacks, no forced base64 RAM decoding). Keep `.b64` fallback logic only as a non-intrusive resilience layer.
- **Arabic RTL:** Default `dir="rtl"` for Arabic sections/decks; isolate English terms, URLs, and numbers inside `dir="ltr"` spans to avoid digit reversal.

## ELITE-v22 Flagship Expansion (Independent Color Systems)
- **Project 7 — Supply Chain & Delivery SLA (`#supply-chain-lab`):** Matte Graphite `#0f1419` + Emerald `#10b981` + Bone `#f2ede4` (`5,000` synthetic simulated orders, SQLite + Python test suite, live browser filtering, clearly labeled conceptual demo).
- **KHEMET — Desert Sanctuary Hospitality (`#flagship-brands`):** Deep Espresso `#1b1410` + Burnished Sand `#d4b589` + Terracotta `#a85c42` + Limestone `#f3eadf` (editorial serif luxury).
- **PULSEGRID — Clean-Energy EV Hardware (`#flagship-brands`):** Ice White `#f4f7f9` + Carbon `#0f172a` + Electric Cyan `#06b6d4` + Aluminum `#cbd5e1` (Swiss industrial modernism).
- **Swiss Cobalt Strategy Deck (`#swiss-deck`):** Off-White `#f8fafc` + Cobalt Blue `#1d4ed8` + Graphite `#0f172a` (6-slide interactive board briefing, illustrative template).

