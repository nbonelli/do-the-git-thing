# Changelog

All notable changes to this skill are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [v0.3.0] - 2026-12-19

### Added

- `Split` step: a multi-part prompt becomes a numbered list of atomic items (Object / Change / Check, field, clear or fuzzy), kept visible until Evidence.
- Field-words protocol: read the project bible and the codebase first, name the exact field, and translate fuzzy adjectives into configurable levers practitioners tune.
- Golden rule: clear parts are kept as written; only fuzzy parts are reframed; the whole request comes back as one block for one validation.
- Four worked examples in `references/reframe.md`: 3D lighting, frontend UI, backend API performance, and a multi-part request.
- `Load when` table in `SKILL.md` linking every reference directly.
- `references/sources.md`, restored with the origin sources and the skill-authoring references.
- `evals/triggers.json` with should-trigger and near-miss prompts, in French and English.
- `validate-skill` GitHub Action: frontmatter, description length, `SKILL.md` size, reference links, and eval JSON.
- Demo GIF in the README and a before / after comparison.
- xQc "do the git thing" header GIF in the README.

### Changed

- `description` rewritten around user intent in French and English, targeting vague, multi-part, prototype, and vibe-coding prompts, and excluding clear small fixes. `when_to_use` added for Claude Code.

## [v0.2.0] - 2026-12-18

- A precise request starts on the first turn. A fuzzy request still waits for the rewritten prompt.
- Later turns keep one git baseline, named evidence for each accepted behavior, and a pyramid that closes only when the design boundary, the check, and the runtime proof are all there.
- skills.sh badge restored.

## [v0.1.0] - 2026-12-18

- First public release: align a rough prompt in the user's field, checkpoint with git, build the core loop, prove it with evidence, and harden repeated mistakes.

[v0.3.0]: https://github.com/nbonelli/do-the-git-thing/compare/v0.2.0...HEAD
[v0.2.0]: https://github.com/nbonelli/do-the-git-thing/compare/v0.1.0...v0.2.0
[v0.1.0]: https://github.com/nbonelli/do-the-git-thing/releases/tag/v0.1.0
