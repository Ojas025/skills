# Content patterns

Build an editorial progression, not a boilerplate checklist. The Nod reference combines a distinctive hero, real capability demonstrations, use-case cards, trust explanation, measured results, architecture and roadmap; borrow that progression, not its branding.

## Choose modules based on purpose

| Module | Include when | Treatment |
|---|---|---|
| Identity and promise | Always | Name, concrete one-line outcome, visual identity, primary action |
| Motivation | Problem is not obvious | Brief problem, audience and distinctive approach |
| Demo and capabilities | Observable results exist | 2–5 high-value capability stories: outcome, real evidence, caption |
| Use cases | Multiple distinct workflows | Compact scenario cards, not generic feature synonyms |
| Quickstart | Runnable project | Copyable minimal setup and first result; surface early for libraries/CLI |
| Capability matrix | Support varies by platform or mode | Clear implemented/experimental/unsupported states |
| Measured results | Actual benchmark/evaluation exists | Chart or compact metric cards with methodology |
| Architecture | Complexity is meaningful | Component diagram with boundaries and decisions |
| Runtime workflow | Temporal behavior matters | Separate lifecycle, sequence, state or dataflow visual |
| Technical differentiators | Nontrivial engineering | Explain constraint, mechanism, consequence; not stack logos |
| Trust and limitations | Relevant to risk or adoption | Explain verified boundaries, caveats, maturity |
| Stack | Helps evaluation or maintenance | Technology → responsibility; omit trivial dependencies |
| Testing and reproduction | Evidence or reproducibility matters | Strategy, verified commands, datasets and evaluation links |
| Roadmap | Real plans exist | Clearly distinguish current from future |
| FAQ | Recurring questions exist | Collapsible secondary content |
| Community and references | Applicable | Docs, issues, contribution, actual license, citation, maintainer links |

Typical order: hero → proof → capability stories → first use → engineering/results → limitations → next steps. Move measurable performance high if it is the central promise. For a tiny library, a short executable example may replace most modules. For a portfolio prototype, prioritize demonstrable outcomes and engineering choices without implying public adoption. For a mature product, prioritize installation, support and documentation paths.

## Select proof by project type

| Type | Useful primary evidence |
|---|---|
| Web/mobile product | Actual screenshot or recorded interaction with outcome caption |
| CLI | Real recorded terminal session, example command and output |
| SDK/library | Minimal working snippet and resulting behavior |
| API/backend | Actual request/response, system boundary diagram, verified performance |
| ML/CV | Representative input/output, model evaluation, hardware and dataset context |
| Research | Method, experiment visualization, reproducible results, citation |
| Data pipeline | Before/after sample, lineage or transformation diagram |
| Infrastructure | Operational metrics, deployment topology, demonstrated recovery |
| Agentic application | Observable task trace, inputs/outputs, evaluation and approval boundaries |

Use plain native Markdown for details; reserve editorial images for meaningful proof or framing. Do not repeat the same information in a banner, heading, table and paragraph.

## Reference examples

- Nod (user-provided example): branded visual continuity, outcome-first feature stories, concrete scenarios, trust model, transparent evaluation context, compact architecture.
- [uv](https://github.com/astral-sh/uv): performance-led opening with benchmark chart and concise working examples.
- [Immich](https://github.com/immich-app/immich): accessible demo, feature matrix and documentation links.
- [Ollama](https://github.com/ollama/ollama): direct onboarding and runnable usage.
- [GitHub README guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes): purpose, usefulness, getting started, support.
- [Open Source Guides](https://opensource.guide/starting-a-project/): community documentation and clear expectations.

Use references for principles, not copied visuals, claims or text.
