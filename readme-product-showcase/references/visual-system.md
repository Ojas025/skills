# Visual system and asset direction

## Art direction

Offer distinct directions only when the user has not selected one: minimal editorial (restrained typography, whitespace), technical blueprint (structured grids, schematic motifs), product showcase (actual interface compositions), or another project-specific direction. Never force a preset or copy a reference project's identity.

Translate the chosen direction into a reusable palette, type scale, motif, icon style, padding, border language and image widths. Use one dominant accent, optional secondary accent and neutrals; ensure text contrast. Keep section banners subordinate to the hero. Use a repeated detail to establish visual rhythm rather than repeating the same large graphic.

## Composition

- Hero: concise wordmark, value statement, intentional composition, no giant empty banner. Keep critical copy in real Markdown/HTML text.
- Badges: retain only useful status, release, license, package or CI indicators; use a consistent restrained treatment. Avoid giant technology badge walls.
- Capability showcase: real screenshot or output in a consistent branded frame, outcome heading, short caption explaining what happened. Crop to relevant evidence without hiding limitations.
- Use-case cards: optional small grid with readable titles and brief scenarios; avoid image-only text and fragile multi-column layouts.
- Architecture: group components by responsibility, use meaningful arrows and boundaries, reduce crossings, maintain consistent iconography and palette. Use Mermaid for maintainability or SVG when exact composition matters.
- Results: chart or metric cards with readable units, labels, baseline and context; never encode meaning by color alone.
- Technical text: left-aligned, readable, copyable; reserve centered treatment for hero and short captions. Alternate visual and textual density.

## Renderer constraints

GitHub sanitizes HTML and does not behave like a custom web page. Prefer native Markdown and supported HTML; no reliance on custom CSS or JavaScript. Use relative asset links and semantic headings. For dual-theme assets:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/readme/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/assets/readme/hero-light.svg">
  <img src="docs/assets/readme/hero-light.svg" alt="Descriptive project visual">
</picture>
```

Preserve meaningful text in Markdown even when branded graphics are used. Avoid tiny labels, high-density desktop-only grids, excessive GIF weight and external dependencies. Use SVG for vector art, PNG/WebP for screenshots, short optimized recordings where supported, a linked video for long demos. Retain editable diagram/chart sources.

References: [theme-aware images](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github), [advanced formatting](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting), [collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections), [Shields](https://shields.io/).
