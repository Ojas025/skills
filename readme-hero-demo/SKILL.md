---
name: readme-hero-demo
description: Design premium GitHub README showcases with original wide branded banners, concise product messaging, verified badges, real product screenshots and short cinematic product demos, including reproducible VHS terminal GIFs. Use for README makeovers, project launches, portfolio repositories, UI walkthroughs, command-line demos, and generating or refreshing repository showcase assets.
---

# README Hero and Product Demo

Make the opening of a repository feel like a polished product launch, without turning the README into an inaccessible poster. Preserve the useful documentation below it. Deliver real, repeatable demonstrations, not invented functionality.

## Design references

Use these three references by default, adapting the idea to the repository's own identity:

- [LobeHub](https://github.com/lobehub/lobehub#readme): a wide original brand banner, strong centered hierarchy, concise value proposition, useful links and an embedded product video.
- [n8n](https://github.com/n8n-io/n8n#readme): a broad hero graphic followed by a clear description and a large, readable screenshot of the actual visual workflow. Apply this product-first composition to animated walkthroughs too.
- [VHS](https://github.com/charmbracelet/vhs#readme): polished terminal windows with natural typing, real command execution, readable results and repeatable recordings defined in a tape file.

Do not import the reference projects' branding, use their assets as substitutes, imitate their exact compositions or claim their features. Their layout, hierarchy, capture methods and editorial pacing are inspiration only.

## 1. Understand the project

Inspect the repository before writing or making images. Read the existing README, relevant source entry points, manifests, release and license information, documented run commands, and brand assets.

Determine:

- Canonical name, audience, purpose and strongest one or two verified differentiators.
- Whether the showcase should demonstrate a web UI, desktop UI, CLI/TUI, API, library or a combination.
- Original logo, palette, typography, screenshots, existing recordings and supported platforms.
- A short complete workflow with a clear start, action and observable payoff.
- Which real links and metadata are useful to the viewer: documentation, installation, demo, release, license, CI status, supported frameworks or integrations.

Never invent release numbers, benchmarks, compatibility, stars, user counts, integrations, security claims or generated outputs. Confirm the evidence or omit the claim.

## 2. Build a branded hero

Preferred layout, in order:

1. **Wide project-specific banner.** Use an existing appropriate banner or design an original one.
2. **One H1.** Use the exact project name in readable HTML/Markdown.
3. **Short value proposition.** One strong sentence and, optionally, one more line explaining the verified differentiator.
4. **Useful navigation links and badges.** Keep them compact and relevant.
5. **Large real product preview.** Use a demo GIF, embedded video when supported, or a genuine screenshot with a linked recording.

### Banner art direction

Choose a project-specific visual concept, not a universal generic gradient. A developer library could feature an original diagram or technical pattern; an AI app could use an original conceptual illustration or recognizable, truthful product detail; a visual application could use a carefully cropped genuine screenshot. Treat the banner as branding and the demo as proof.

- Prefer a wide horizontal composition around 3:1 or 4:1, typically 1600–2000 px wide before export. Adjust for real assets and cropping.
- Use an existing brand palette if available, or choose a restrained palette based on the project's personality. Keep a single accent or coherent set of colors.
- Prefer a clear focal point, intentional negative space, crisp visual edges and a simple composition that reads on mobile.
- Reuse only authorized project-owned logos. If the project has no logo, use its name as a wordmark; don't invent a corporate identity unless requested or appropriate to the showcase.
- Use image generation, when available and appropriate, for original conceptual background artwork or illustration. Supply the project's visual concept, palette, aspect ratio and whitespace requirements. Do not generate fake screenshots or UI controls that suggest unsupported functionality.
- Keep the H1 and essential tagline accessible outside the image. If lettering is included in the banner, check spelling and contrast; do not repeat decorative titles unnecessarily.
- Verify appearance against both light and dark GitHub backgrounds, with separate banner variants and a picture element if genuinely needed.
- Avoid stock-photo filler, excessive gradients, busy textures, fake product metrics and illegible miniature UI.

If an original banner cannot be generated, design a minimal wordmark-led hero and state the limitation. Do not quietly substitute a reference project's header.

### Copy and badges

Use specific language that explains the outcome, not just the stack. Keep links such as Documentation, Live Demo and Installation only when the destinations are valid. Include roughly three to five substantiated badges when useful. Prefer consistent badge styling and local assets when external badge service availability is uncertain. A badge must link to its actual source. No fake license, release, CI, platform or popularity badge.

## 3. Plan the demonstration

Pick the product's strongest working interaction, not a screen recording of the README. Use real data that is safe to display.

| Phase | Typical time | Desired outcome |
|---|---:|---|
| Establish | 0–2 s | Recognizable product screen or terminal command. |
| Act | 2–8 s | One or two meaningful actions shown at natural pace. |
| Payoff | 8–15 s | Visible, legible result with time to understand it. |

Keep most GIFs around 6–15 seconds. Extend to 20–30 seconds for a genuinely useful multi-stage flow, rather than racing through it. Use separate demos for unrelated features. Leave the final result visible for about 2 seconds or longer if text needs reading.

Example workflows: upload a document and ask for an answer; build or trigger a visual workflow and show its output; filter a dashboard and reveal changed results; run a CLI command and show the actual response; run a library's real example end-to-end.

## 4. Capture a real visual-product walkthrough

For web apps or graphical tools, prefer genuine recordings in the style of a product launch video:

1. Launch the project using documented instructions in an isolated test environment. Confirm that the feature works before capturing.
2. Choose a clean test account and relevant sample data. Set a consistent viewport near 1280x720 or larger if the content needs it.
3. Use authorized browser automation, Playwright video recording, actual viewport screenshots, or a desktop recording tool to carry out the shot plan. Capture the real application, not a stand-in.
4. Keep the main interaction visible and avoid distracting browser chrome. Use deliberate cursor movement, meaningful transitions and readable pauses. A restrained crop, zoom or highlight is acceptable when it helps the viewer follow the actual action; do not obscure evidence or fake transitions.
5. Present the result in the product's own UI. If the workflow is complicated, start with a clear full-product screenshot (as in n8n's product preview) and place the focused animation beneath it.
6. Check that the recording proves the feature shown in its caption. Remove irrelevant waits and redact sensitive information without altering the meaning of the result.

Record silent media unless the user requests audio. Avoid publishing real messages, purchases, production changes, private user data, credentials, or destructive operations. Do not grant permissions, install runtime dependencies or launch persistent services without appropriate authorization.

## 5. Capture CLI/TUI demos with VHS

Use VHS as the preferred real terminal recorder rather than animating fabricated output or showing a handful of static transcript frames. Save the tape source so the demonstration is reproducible.

Check whether VHS and FFmpeg are installed, and whether the shell and application are accessible:

```bash
vhs --version
ffmpeg -version
```

If missing, obtain appropriate authorization and follow the upstream [installation documentation](https://github.com/charmbracelet/vhs#installation). Use a supported official package or pinned release. Do not pipe unknown remote scripts into a shell. Run in the repository's safe test working directory or isolated environment.

### Tape template

Create `assets/demo.tape`, replacing the example command and expected result with the actual project's validated workflow. Use a different theme or size where appropriate. This example uses a harmless shell command to show syntax only; never use its output as a product demo.

```tape
Output assets/demo.gif

Set Shell "bash"
Set Width 1200
Set Height 675
Set FontSize 24
Set Theme "Catppuccin Frappe"
Set Padding 28
Set Margin 18
Set MarginFill "#171C25"
Set WindowBar Colorful
Set BorderRadius 12
Set TypingSpeed 55 ms
Set Framerate 24

Sleep 500 ms
Type "echo demo-ready"
Sleep 300 ms
Enter
Sleep 3 s
```

Place settings and optional Require declarations at the start of the tape. Pick a shell that exists on the host; use a theme listed by the installed version (`vhs themes`) and an available monospace font. Use a large font that remains legible at README width. Keep the command line, input prompts and important output visible without wrapping or clipping.

For variable-duration interactive programs, use `Wait+Screen /actual prompt or result/` with a verified regex and appropriate timeout instead of sending keys prematurely. Use `Type` and `Enter` for authorized sample inputs. Hide noise through application-supported quiet flags or safe output filtering; do not hide failures, fabricate success, or simulate output with echo commands. Use VHS's Hide/Show only for setup or cleanup outside the demonstrated workflow.

Run the tape from the repo root:

```bash
mkdir -p assets
vhs assets/demo.tape
```

Inspect the GIF and check the original command's exit status separately when needed. Replay the tape to catch timing issues. Do not publish the tape or GIF to an external VHS service unless expressly requested.

If VHS cannot run, fall back to an authorized terminal recorder, a real PTY transcript rendered as a labeled replay, or an actual screen recording. Disclose the fallback and any timing edits. Never simulate streaming for a program that only prints a final result. If the project cannot run, deliver a storyboard and report the blocker; do not claim to have captured a real feature.

## 6. Export the assets

Prefer the repository's existing asset convention. Default to:

```text
README.md
assets/
  banner.png
  demo.gif
  demo.tape      # CLI/TUI only, if VHS used
  screenshot.png # optional, authentic product preview
```

Use local relative paths. Optimize the banner with a suitable PNG/JPEG/WebP format and ensure legibility. Where available, keep original capture footage and source tape separate from the optimized output. Prefer GIF for silent auto-loop playback in README; if the animation becomes too large, use a static screenshot linking to a verified hosted video, or a supported GitHub video attachment with a static fallback.

For converting genuine video footage to a compact loop using an optimized palette:

```bash
ffmpeg -i capture.mp4 -an -filter_complex "[0:v]fps=12,scale=960:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer:bayer_scale=3" -loop 0 assets/demo.gif
```

Choose resolution and frame rate based on UI detail; 12–18 fps at 960–1200 px is a reasonable starting point for visual demos. Preserve readable text; trim idle footage before reducing clarity. Aim for a few MB or less when feasible, but do not degrade a meaningful recording just to meet an arbitrary size target.

## 7. Assemble README.md

Adapt this template to the repository. Replace every placeholder and omit sections without validated assets or links.

```html
<p align="center">
  <img src="assets/banner.png" alt="PROJECT_NAME — original project banner" width="100%">
</p>

<h1 align="center">PROJECT_NAME</h1>

<p align="center">
  <strong>One specific sentence explaining why the project matters.</strong><br>
  One short, verified supporting detail.
</p>

<p align="center">
  <a href="VERIFIED_DOCS_URL">Documentation</a> ·
  <a href="VERIFIED_DEMO_URL">Live Demo</a>
</p>

<p align="center">
  <a href="VERIFIED_RELEASE_URL"><img src="VERIFIED_RELEASE_BADGE_URL" alt="Release"></a>
  <a href="VERIFIED_LICENSE_URL"><img src="VERIFIED_LICENSE_BADGE_URL" alt="License"></a>
</p>

<p align="center">
  <img src="assets/demo.gif" alt="Specific real workflow and its visible result" width="100%">
</p>

<p align="center"><sub>Explain what the demonstration shows in one sentence.</sub></p>
```

Use one coherent hero. If the banner already communicates the visual identity, avoid a redundant decorative logo row. For a CLI project, a compact wordmark and beautiful VHS demo may be more effective than a huge illustration. For UI projects, make the actual product preview the focal point immediately after the brand introduction.

Preserve architecture, installation, usage, features, licensing and attribution beneath the hero. Do not remove unrelated documentation or produce an indistinguishable clone of another project's branding.

## 8. Validate and deliver

- Check every claim and badge against the actual repository and generated assets.
- Verify all relative asset paths and the visual hierarchy in README rendering. Check light/dark backgrounds and mobile-size legibility.
- Confirm the demo decodes, has multiple frames, shows the genuine result, and has a readable end hold. Review any edits and ensure no private data is visible.
- For VHS, ensure the generated tape references real safe commands and is repeatable. Report if replay or a particular tool could not be tested.
- Review the README diff and preserve unrelated sections.
- Deliver the modified README, original banner, real demo asset, and tape when applicable. Include a preview if useful. If a capture failed, provide the completed hero and specific reason, with a storyboard rather than fabricated footage.
- Do not commit, push, publish externally or change the user's repository without authorization.

The default aesthetic should be recognizable as a cohesive product launch rather than a generic logo, badge strip and static terminal screenshot.
