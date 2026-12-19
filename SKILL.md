---
name: do-the-git-thing
description: "Detect underspecified build requests, reframe them in the user's field, then ship. Use when a prompt leaves the object, the change, or the check unfilled, when two readings would change the build, when prototyping software or media, when parallel agents need one git checkpoint, or when a repeated agent mistake should become a deterministic check."
---

Fix the inner loop before you scale the outer loop.

The field is the one the user brought: an interface, a service, a desktop tool, a 3D scene, an edit, a game, or another craft. Use that field's words, its tunable constants, and its notion of a result someone can operate.

## Detect

On a new session and any turn whose goal is a new problem, fill three slots from the user's words, earlier accepted messages, and discovery reads:

- **Object** — what changes
- **Change** — the new behavior, value, or treatment
- **Check** — the observation that shows the change landed

A discovery read may fill Object. Change fills only when the request names the new behavior, value, or treatment. Check fills when the request names the observation, or when the named change is itself the observation: a value, a rename, a flag. A convention found in the files is a reading for Align, and leaves Change empty. A slot filled only by guessing is empty. Two fills that would change the build leave the request underspecified.

**Done when:** each slot is filled or named empty, and the tree is unchanged.

A request is specified when all three slots fill and one build follows. A specified request continues at [`references/build.md`](references/build.md) on this turn. An underspecified request continues at Align. The tree stays as it is until the user accepts that message. This turn ends on that message.

A correction inside an accepted prompt continues at the build step it changes.

When this skill is in the prompt, Detect is the first work of a new problem. A local retouche skill, an `AGENT.md` routing line, and a habit of building on the first turn wait until Detect has finished.

## Align

### 1. In your own words

Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use the user's language. This step is the whole of `/in-your-own-words`, written here.

**Done when:** the first user-facing message states the goal and the problem in one or two sentences.

### 2. Reframe

On that same turn, follow [`references/reframe.md`](references/reframe.md). Read that file before the first reply.

The first user-facing message holds, in the user's language: the restatement, two or three field terms with one plain sentence each, the reading those words and files support, one rewritten prompt of three to five lines, and one line asking the user to accept or edit.

A field term is a word from the user's craft. A file name, function name, or local skill name is a reading for the agent after acceptance.

**Done when:** that message holds those parts, the tree is unchanged, and the turn ends.

After the user accepts that message, or edits the rewritten prompt, follow [`references/build.md`](references/build.md).
