[![skills.sh](https://skills.sh/b/nbonelli/do-the-git-thing)](https://skills.sh/nbonelli/do-the-git-thing)

# do-the-git-thing

> "Install git, whatever git is. Do the git thing."

A skill for building with agents in any software or media field, when the prompt is still in everyday words.

The agent restates your goal in its own words, offers one rewritten prompt in the precise terms of the field, then builds the smallest runnable core on a shared git checkpoint and proves it by running it.

## Loop

1. **In your own words** — goals and problem, in the same message as the reframe.
2. **Reframe** — for a fuzzy request, the expert terms and one rewritten prompt, in that same message. The form lives in this repo. An installed `/in-your-own-words`, `/reframe`, or `/sharpen` takes the step only when the user invokes it.
3. **Checkpoint** — one atomic commit per reason, every worker on the same commit. The message says why, and the code in it follows clean code.
4. **Core loop** — the smallest slice a person can operate in that field, live debug constants, a reference you can point at. Polish after you pick.
5. **Evidence** — tests, captures, traces from the running product.
6. **Pyramid** — a repeated mistake climbs into the repo: design, then checks, then runtime evidence, prose last.
7. **Bible** — one short file so the next session starts aligned.

## Install

```bash
npx skills add nbonelli/do-the-git-thing
```

Pin a release with `npx skills add nbonelli/do-the-git-thing@v0.1.0`.

Or copy this folder (the one that contains `SKILL.md`) to:

- Cursor: `.cursor/skills/do-the-git-thing/` or `~/.cursor/skills/do-the-git-thing/`
- Claude Code: `.claude/skills/do-the-git-thing/` or `~/.claude/skills/do-the-git-thing/`
- Codex: `.agents/skills/do-the-git-thing/` or `~/.agents/skills/do-the-git-thing/`

## Layout

```text
SKILL.md
references/reframe.md
references/checkpoint.md
references/commits.md
references/trust-pyramid.md
```

`SKILL.md` is what the agent loads. The reference files load only on the step that names them.

## Credit

Practices from xQc's coding streams, Lauren Tan (`@poteto`), Thariq Shihipar, and Thibault Sottiaux. Steps 1 and 2 follow pstack's `/in-your-own-words`, `/reframe`, and `/sharpen`. Commit shape follows atomic commits and Robert C. Martin's clean code. Written with Matt Pocock's writing-for-agents.

## License

MIT
