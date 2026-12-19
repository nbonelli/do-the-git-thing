# do-the-git-thing

[![validate-skill](https://github.com/nbonelli/do-the-git-thing/actions/workflows/validate-skill.yml/badge.svg)](https://github.com/nbonelli/do-the-git-thing/actions/workflows/validate-skill.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/nbonelli/do-the-git-thing)](https://github.com/nbonelli/do-the-git-thing/releases)
[![Skills](https://www.skills.sh/b/nbonelli/do-the-git-thing)](https://www.skills.sh/nbonelli/do-the-git-thing)
![Works with Claude Code, Cursor, Codex](https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Cursor%20%7C%20Codex-555555)

> "Install git, whatever git is. Do the git thing."

<p align="center">
  <img src="assets/xqc-do-the-git-thing.gif" alt="xQc: do the git thing — I don't know what it is, but just do that" width="480" /><br />
  <sub>Clip: <a href="https://xqc.academy/git/do-the-git-thing">xqc.academy/git/do-the-git-thing</a></sub>
</p>

**Turn rough, multi-part, everyday-language prompts into precise work in your field, validate once, then build and prove it runs.**

![Demo: a multi-part prompt is split, the fuzzy part is translated into field terms, one validation, then build, proof, and a git checkpoint](assets/demo.gif)

## Before / after

**Lighting / 3D**

| You type | The skill replies |
|---|---|
| `give the scene nice lighting` | Field: 3D lighting. **Global illumination** (light bounces between surfaces), **color grading** (the mood sits in the final image), **bloom** (bright areas glow softly).<br>Rewritten prompt: *Add one bounce of global illumination, a soft bloom on bright sources, and a light warm grade. Done when the character stays readable in the darkest corner. Show the current frame next to the new one.*<br>Reply yes, or edit the prompt. |

**Multi-part request**

| You type | The skill replies |
|---|---|
| `Add an Export CSV button in the header, keep the dark theme, and make the page feel more modern` | Split:<br>1. Export CSV button in the header — clear<br>2. Keep the current dark theme — clear<br>3. Make the page more modern — fuzzy<br>Only item 3 is worked on: **typographic scale**, **spacing scale**, **design tokens**.<br>One block, items 1 and 2 kept as written, item 3 made precise. One validation. |

Clear parts are never rewritten or questioned. Only the fuzzy parts get field words.

## Loop

1. **Detect** — fill Object, Change, and Check for each item.
2. **Split** — a multi-part prompt becomes a numbered list of atomic items, each marked clear or fuzzy. The list stays visible until Evidence.
3. **Align** — for fuzzy items only: the goal in your words, the exact field, and two or three configurable field levers. One rewritten block for the whole request, and one validation.
4. **Checkpoint** — mixed work is cut into one-reason commits. The baseline is the latest commit where the core loop runs. Every worker sits on that commit.
5. **Core loop** — the smallest slice a person can operate in that field, live debug constants, a reference you can point at. When the direction is still open, 3 to 5 scrappy prototypes, then one pick.
6. **Evidence** — for each item and each behavior the accepted prompt names, a screenshot, a recording, or a test log from the running product.
7. **Pyramid** — a repeated mistake climbs into the repo: a design boundary and the check that protects it, then runtime evidence, prose last.
8. **Bible** — before the session ends, one short file with the accepted vocabulary, so the next session starts aligned.

## Install

```bash
npx skills add nbonelli/do-the-git-thing
```

Listed on [skills.sh](https://www.skills.sh/nbonelli/do-the-git-thing). Pin a release with `npx skills add nbonelli/do-the-git-thing@v0.2.0`.

Or copy this folder (the one that contains `SKILL.md`) to:

| Tool | Project | Personal |
|---|---|---|
| Claude Code | `.claude/skills/do-the-git-thing/` | `~/.claude/skills/do-the-git-thing/` |
| Cursor | `.cursor/skills/do-the-git-thing/` | `~/.cursor/skills/do-the-git-thing/` |
| Codex | `.agents/skills/do-the-git-thing/` | `~/.agents/skills/do-the-git-thing/` |

**Manual invocation:** type `/do-the-git-thing` in the agent chat.

**If it does not trigger on its own:**

- Check that the folder sits in one of the paths above and contains `SKILL.md` at its root.
- Start a new session, then describe the task with the words you would use naturally ("prototype", "make it nicer", "make it more…").
- Invoke it with `/do-the-git-thing` for that message.
- In Claude Code, run `claude --debug` to see frontmatter parse errors, and `/context` to see whether the skill listing is over budget.

## Origin

In December 2026, xQc vibe-coded games live and kept asking his agents to "do the git thing". AI engineers joined the stream and the calls around it: Lauren Tan (`@poteto`), Thariq Shihipar (`@trq212`), and Thibault "Tibo" Sottiaux (`@thsottiaux`). This skill turns what they unlocked into one actionable loop: translate everyday words into field terms, checkpoint with git, build the core loop first, prove it with evidence, and lock repeated mistakes into checks. Lauren Tan's talk *All Code Is Slop (Except Mine)* supplies the trust pyramid.

Sources and links: [`references/sources.md`](references/sources.md).

## Layout

```text
SKILL.md
references/reframe.md
references/build.md
references/checkpoint.md
references/commits.md
references/trust-pyramid.md
references/sources.md
evals/triggers.json
```

`SKILL.md` holds Detect, Split, and Align, plus a `Load when` table that links every reference directly. Each reference loads only on the step that needs it.

## Credit

Practices from xQc's coding streams, Lauren Tan (`@poteto`), Thariq Shihipar (`@trq212`), Thibault Sottiaux (`@thsottiaux`), and Matt Pocock. Steps 1 and 2 of Align follow pstack's `/in-your-own-words`, `/reframe`, and `/sharpen`. Commit shape follows atomic commits and Robert C. Martin's clean code. Written with Matt Pocock's writing-for-agents.

## License

MIT
