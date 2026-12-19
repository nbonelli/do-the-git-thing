# do-the-git-thing

[![Skills](https://www.skills.sh/b/nbonelli/do-the-git-thing)](https://www.skills.sh/nbonelli/do-the-git-thing)

> "Install git, whatever git is. Do the git thing."

A skill for building with agents in any software or media field, when the prompt is still in everyday words.

The agent first checks whether the request names the object, the change, and the check. A specified request builds the smallest runnable core on a shared git checkpoint and proves it by running it. An underspecified request gets one short reply: the goal in your words, two or three field terms, and one rewritten prompt. The turn ends there. Build starts after you accept.

## Loop

1. **In your own words** — goals and problem, in the user's language.
2. **Reframe** — for an underspecified request, two or three field terms, the reading those words support, and one short rewritten prompt, in that same first message. The form lives in this repo and still runs when `/in-your-own-words`, `/reframe`, or `/sharpen` is also invoked. A specified request fills the object, the change, and the check; it skips this step and starts the build.
3. **Checkpoint** — mixed work is cut into one-reason commits. The baseline is the latest commit where the core loop runs. Every worker sits on that commit.
4. **Core loop** — the smallest slice a person can operate in that field, live debug constants, a reference you can point at. When the accepted prompt names the options, build each one. When the direction is still open, 3 to 5 scrappy prototypes, then one pick. Polish after you pick.
5. **Evidence** — for each behavior the accepted prompt names, a screenshot, a recording, or a test log from the running product.
6. **Pyramid** — a repeated mistake climbs into the repo: a design boundary and the check that protects it, then runtime evidence, prose last.
7. **Bible** — before the session ends, one short file with the accepted vocabulary, so the next session starts aligned.

## Install

```bash
npx skills add nbonelli/do-the-git-thing
```

Listed on [skills.sh](https://www.skills.sh/nbonelli/do-the-git-thing).

Pin a release with `npx skills add nbonelli/do-the-git-thing@v0.2.0`.

Or copy this folder (the one that contains `SKILL.md`) to:

- Cursor: `.cursor/skills/do-the-git-thing/` or `~/.cursor/skills/do-the-git-thing/`
- Claude Code: `.claude/skills/do-the-git-thing/` or `~/.claude/skills/do-the-git-thing/`
- Codex: `.agents/skills/do-the-git-thing/` or `~/.agents/skills/do-the-git-thing/`

## Layout

```text
SKILL.md
references/reframe.md
references/build.md
references/checkpoint.md
references/commits.md
references/trust-pyramid.md
```

`SKILL.md` is what the agent loads. On an underspecified request it holds Detect and Align. `references/build.md` loads after the request is specified, or after you accept the rewritten prompt. The other reference files load only on the step that names them.

## Credit

Practices from xQc's coding streams, Lauren Tan (`@poteto`), Thariq Shihipar, and Thibault Sottiaux. Steps 1 and 2 follow pstack's `/in-your-own-words`, `/reframe`, and `/sharpen`. Commit shape follows atomic commits and Robert C. Martin's clean code. Written with Matt Pocock's writing-for-agents.

## License

MIT
