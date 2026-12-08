---
name: readme-design
description: Create, redesign, or review project and repository READMEs with evidence-backed content, product-quality light/dark visual assets, coherent brand systems, real demonstrations, architecture, results, and runnable onboarding. Use for README writing, GitHub repository presentation, open-source landing pages, README visual refreshes, or theme-aware README asset workflows.
---

# Design and write an evidence-led README

Treat README as product landing page plus practical entry point. Make it memorable, useful, truthful, maintainable, and render-safe on GitHub. Show what works; never invent proof.

## 1. Discover before designing

- Read repository instructions, current README, manifests, entrypoints, configuration, tests, CI, releases, docs, and existing visual assets.
- Inspect implementation selectively to verify claims, supported workflows, project maturity, deployment requirements, and distinctive engineering decisions.
- Record compact evidence inventory: claim, supporting path or supplied evidence, status (`verified`, `documented`, `planned`, `unknown`).
- Identify three to five strongest capabilities and strongest real proof. Remove or qualify unsupported metrics, integrations, guarantees, licenses, and production claims.
- Preserve useful links, attribution, warnings, and instructions. Do not alter application code to improve README.

## 2. Resolve brief and evidence gaps

Ask one compact batch only when needed:

- Audience, positioning, desired action, and project maturity.
- Existing brand, palette, light/dark preference, typography, logo, tone, and reference README.
- Real screenshots, recordings, terminal output, diagrams, benchmarks, and sample inputs/outputs.

Wait before committing to unresolved identity or fabricating substitutes. If user delegates, choose and state assumptions. Use clearly labelled placeholders only for missing proof or future work.

## 3. Study reference structure, not appearance

If user provides a reference README, inspect its actual source README and asset layout before implementation. Borrow its information architecture, pacing, proof discipline, theme handling, and CTA pattern; do not copy its palette, motif, wording, illustrations, or branding.

For image-led references, inspect especially:

- Hero image and supporting paragraph order.
- Light/dark `<picture>` pairs.
- Image-based section headings with explicit anchors.
- Button images inside links.
- Badge placement and navigation rhythm.
- Real text retained outside images for commands, lists, details, and translation.

## 4. Decide the visual system explicitly

Before drawing assets, state exactly:

- **One accent colour** with hex value. Use it for emphasis, controls, and recurring marks.
- **Neutrals for both themes**: light and dark background/text pairs with contrast checked.
- **One display face** and **one utility face**. Prefer existing licensed/project fonts; otherwise use explicit fallbacks. Do not silently depend on an unavailable font.
- **One recurring motif** derived from this project’s subject, such as an evidence ledger grid, terminal cursor, map grid, or waveform. Do not reuse the reference project’s motif.
- **One shape rule**: e.g. sharp clipped corners with a thin border, or one consistent radius. Apply it to hero, headings, buttons, cards, and framed proof.

Apply the same accent, neutrals, type, motif, and shape rule to hero, headings, buttons, diagrams, and badges. Keep the design project-specific; the reference supplies structure and discipline only.

## 5. Build editable, theme-aware image assets

Use the bundled scaffold and scripts:

1. Copy `assets/template.html` to repository `readme-assets/assets.html`.
2. Replace its tokens and motif with the project visual system. Keep source text large enough for full-width display (minimum 28px); headings share one height and type size.
3. Put licensed `.woff2` fonts beside the HTML and load them with `@font-face`. Add reliable fallbacks.
4. Give every asset element `data-asset="name"` and `data-alt="what the image says"`.
5. Keep backgrounds transparent unless the card needs its own fill. Use one motif and shape rule throughout.
6. Render at 2× with:

   ```bash
   python3 <skill>/scripts/render.py readme-assets/assets.html docs/readme
   ```

   The script renders light and dark WebP assets, prints ready `<picture>` snippets, warns about small text/heavy files, and writes `_phone.png`.

7. Open `_phone.png` and full-size light/dark assets. Check hierarchy, clipping, contrast, motif consistency, and text at 360px. Fix and render again. Do not commit `_phone.png`.
8. If the renderer is unavailable, do not pretend it ran. Use an available browser/image renderer or create sharp SVG assets directly, inspect both themes, and report the fallback and limits.

Store editable source and portable output under repository conventions, preferably `docs/assets/readme/` or `assets/readme/`. Prefer SVG for crisp geometric identity art and PNG/WebP for screenshots. Keep generated output small.

## 6. Write README with asset-driven layout

- Use real Markdown/HTML text for commands, requirements, lists, API examples, searchable content, and anything readers may translate or copy.
- Use images for identity, hero framing, section headings, buttons, diagrams, and actual proof.
- Give every image alt text that describes its visible message or evidence.
- Use relative paths for GitHub. If README ships to npm/PyPI, use absolute raw URLs and check that renderer separately.
- For theme-aware art, use:

  ```html
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/name-dark.webp" />
    <img src="assets/readme/name.webp" alt="Descriptive text" width="880" />
  </picture>
  ```

- Put button images inside links. Keep one badge style and only badges that inform a decision.
- Image headings do not reliably enter GitHub’s outline or receive automatic anchors. Put `<a name="slug"></a>` before each image heading, or use plain `##` headings for documentation-heavy sections.
- Lead with hero, concrete promise, strongest proof, capability stories, quickstart, architecture/engineering credibility, limitations/status, and next steps. Do not mechanically include every section.
- Distinguish implemented, experimental, documented, planned, and unknown behavior.

## 7. Validate and refine

Run:

```bash
python3 <skill>/scripts/check.py README.md
git diff --check
```

The checker catches GitHub-unsafe `<style>`/`<script>` or class/style attributes, missing image alt text, broken local references, and broken anchors. Also:

- Check README paths, image rendering, anchors, commands, environment variables, and diagrams against the repository.
- Preview light/dark themes and narrow layout. Fix clipping, tiny text, contrast, inconsistent colors, excess weight, and unreadable diagrams.
- Confirm first screen answers what, why, and what next.
- Confirm each major claim maps to evidence and every visual serves a reader question.
- Keep generated phone previews out of commits.
- Review final diff for intended README/assets only.
- Report checks actually run and renderer limitations. Do not claim visual inspection or passing tests that did not happen.

## 8. Deliver

Deliver README, editable asset source, generated assets, and validation results. Note unresolved claims, missing user material, and fallback rendering limits. Do not publish, push, commit, or modify application code unless explicitly authorized.
