---
name: do-the-git-thing
description: "Align, reframe, and ship agent-built work in the user's field. Use when prototyping any software or media, when a prompt is rough or could mean more than one thing, when parallel agents need one git checkpoint, or when a repeated agent mistake should become a deterministic check."
---

Fix the inner loop before you scale the outer loop.

The field is the one the user brought: an interface, a service, a desktop tool, a 3D scene, an edit, a game, or another craft. Use that field's words, its tunable constants, and its notion of a result someone can operate.

Step 1 and step 2 are one message. Step 1 opens a new session and any turn where the goal drifts. A correction inside an accepted prompt continues at the build step it changes. Edits, commits, and new agent tasks wait until the user has accepted that message.

## Align

### 1. In your own words

Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use the user's language. This step is the whole of `/in-your-own-words`, written here.

**Done when:** the message states the goal and the problem in the user's language.

### 2. Reframe

On that same turn, when the request is informal, ambiguous, or could name more than one problem, follow [`references/reframe.md`](references/reframe.md). The field's terms and the one rewritten prompt sit in that same message.

**Done when:** that message holds the restatement and, for a fuzzy request, the field's terms plus one rewritten prompt. A request that is already one precise problem adds nothing here, and later steps use the user's words.

## Build

### 3. Checkpoint

When the project has no git baseline, the tree is an uncommitted experiment, or workers are on different commits, follow [`references/checkpoint.md`](references/checkpoint.md).

**Done when:** the working state is committed, every active worker is on that commit, and rollback is one command.

### 4. Core loop

Build the smallest operable core loop before polish or surrounding infrastructure: the click path, command, frame, or scene a person can actually use. When the direction is still open, build 3 to 5 separate scrappy prototypes and let the user pick. Expose the constants that change the result in this field on a live debug surface (a panel, sliders, or flags). Anchor the target to a concrete reference the user can point at: an image, a clip, a recording, or a working example. After each prototype, ask whether the core actually does the job.

**Done when:** the slice runs end to end, those constants are tunable while it runs, a reference or an explicit acceptance target exists, and the user has judged the slice before polish starts.

### 5. Evidence

Put the artifact in operation: the app, the command, the frame, or the cut. Tests, screenshots, recordings, inspector traces, and state diagrams are the proof that behavior matches the accepted prompt and the reference.

**Done when:** that evidence covers each behavior the accepted prompt names.

## Keep

### 6. Pyramid

When a fix corrects a class of mistake, follow [`references/trust-pyramid.md`](references/trust-pyramid.md). Climb in order: codebase design, static checks, runtime or formal evidence, prose last.

**Done when:** the class is blocked by structure, types, lint, or a test, or it is a judgment call written as one prose rule. In the area you touched, the remaining examples match the new rule.

### 7. Bible

Keep one short repo-local bible (`BIBLE.md` or `docs/bible.md`): the goal, the core loop, the accepted vocabulary, the references, and a feature map of what a person actually operates. Put a repeated correction into a skill or a CLI at the highest pyramid layer that can hold it.

**Done when:** a new session can orient from the bible in one read, and a repeated correction has a deterministic home when one can exist.

## Standing rules

**Garden.** Every file is a prompt for the next agent. Shipping includes pruning the pattern you replaced, in the area you touched.

**Root cause.** A comment states an invariant that types and names cannot carry. The fix changes the cause. The lint message names the pattern to use.

**Swarm.** Before spawning a second worker, read the Swarm section of [`references/checkpoint.md`](references/checkpoint.md).

**Atomic.** Before each commit, follow [`references/commits.md`](references/commits.md). One commit carries one reason, the message states it, and the core loop still runs at that commit.
