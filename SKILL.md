---
name: do-the-git-thing
description: "Align, reframe, and ship agent-built work in the user's field. Use when prototyping any software or media, when a prompt is rough or could mean more than one thing, when parallel agents need one git checkpoint, or when a repeated agent mistake should become a deterministic check."
---

Fix the inner loop before you scale the outer loop.

The field is the one the user brought: an interface, a service, a desktop tool, a 3D scene, an edit, a game, or another craft. Use that field's words, its tunable constants, and its notion of a result someone can operate.

Step 1 opens a new session and any turn whose goal is a new problem. A correction inside an accepted prompt continues at the build step it changes.

When the request is informal, ambiguous, or could name more than one problem, step 1 and step 2 are one message. Edits, commits, and new agent tasks wait until the user accepts that message. When the request is already one precise problem, step 2 stays quiet and the build starts on this turn.

## Align

### 1. In your own words

Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use the user's language. This step is the whole of `/in-your-own-words`, written here.

**Done when:** the message states the goal and the problem in the user's language.

### 2. Reframe

On that same turn, when the request is informal, ambiguous, or could name more than one problem, follow [`references/reframe.md`](references/reframe.md).

**Done when:** that message holds the restatement, two or three field terms, the reading those words support, and one rewritten prompt. A precise request skips this step, and later steps use the user's words.

## Build

### 3. Checkpoint

When the project has no git baseline, the tree is an uncommitted experiment, or workers are on different commits, follow [`references/checkpoint.md`](references/checkpoint.md).

**Done when:** git exists, mixed dirty work is cut into one-reason commits, the baseline is the latest commit where the core loop runs, every active worker is on that commit, and rollback is one command. A tree that has never been green waits for the first running slice, then that slice becomes the baseline.

### 4. Core loop

Build the smallest operable core loop before polish or surrounding infrastructure: the click path, command, frame, or scene a person can actually use. When the accepted prompt names the options, build each one as a scrappy prototype. When the direction is still open, build 3 to 5 separate scrappy prototypes. Then ask the user to pick one. Expose the constants that change the result in this field on a live debug surface (a panel, sliders, or flags). Anchor the target to a concrete reference the user can point at: an image, a clip, a recording, or a working example.

**Done when:** each live prototype runs end to end, those constants are tunable while they run, a reference or an explicit acceptance target exists, and the user has picked the slice before polish starts. One accepted reading needs one such slice.

### 5. Evidence

Put the artifact in operation: the app, the command, the frame, or the cut. For each behavior the accepted prompt names, keep one artifact from the running product: a screenshot, a recording, or a test log.

**Done when:** every named behavior has that artifact, and the artifact matches the accepted prompt and the reference.

## Keep

### 6. Pyramid

When a fix corrects a class of mistake, or you are about to call an area done, follow [`references/trust-pyramid.md`](references/trust-pyramid.md). Climb in order: codebase design, static checks, runtime or formal evidence, prose last.

**Done when:** a design boundary exists, the static check that protects it fails on the old pattern, and runtime evidence shows the remaining examples in the touched area match. A judgment call that design, checks, and evidence cannot express is one prose rule.

### 7. Bible

Before the session ends, write one short repo-local bible (`BIBLE.md` or `docs/bible.md`): the goal, the core loop, the accepted vocabulary, the references, and a feature map of what a person actually operates. Put a repeated correction at the highest pyramid layer that can hold it: a design boundary, a static check, a runtime command, then a skill or a CLI.

**Done when:** a new session can orient from the bible in one read, the accepted vocabulary is in that file, and a repeated correction has a deterministic home when one can exist.

## Standing rules

**Garden.** Every file is a prompt for the next agent. Shipping includes pruning the pattern you replaced, in the area you touched.

**Root cause.** A comment states an invariant that types and names cannot carry. The fix changes the cause. The lint message names the pattern to use.

**Swarm.** Before spawning a second worker, read the Swarm section of [`references/checkpoint.md`](references/checkpoint.md).

**Atomic.** Before each commit, follow [`references/commits.md`](references/commits.md). One commit carries one reason, the message states it, and the core loop still runs at that commit.
