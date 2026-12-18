# Reframe

Follow this on the same turn as step 1 of [`SKILL.md`](../SKILL.md), when the request is informal, ambiguous, or could name more than one problem.

This form is the step. It runs with no other skill installed. When the user invokes an installed `/in-your-own-words`, `/reframe`, or `/sharpen`, still run this form in the same message. That skill may add; this form stays.

The user-facing message holds four things, in the user's language: the restatement, two or three terms, the reading their words and files support, and one rewritten prompt. Building starts after the user accepts that message or edits the prompt.

## Form

1. If the words could name more than one problem, list two or three. For each, give the expert term, its meaning in one plain sentence, and the sign that tells it apart. Say which reading their words and their files support, and why.
2. Rewrite the request in those terms, drawn from the user's field. Keep the specific intent that pulls the result off the generic average. Name a scope the model can execute cleanly. Leave taste and product choices to the user. Where two readings still change the build, the prompt tells the agent to prototype those options and recommend one from what it observed.

The rewritten prompt carries the deeper task: the raw material to start from, the experiment that settles a choice, and the artifact that shows the result is right.

## Examples

The field changes. The form does not.

Rough request: "make the save feel instant, no spinner hell."

- **Optimistic UI** — the interface shows the success before the server answers, and rolls back if the request fails. Sign: they care that the click already feels done.
- **Pending state** — the control shows an honest wait. Sign: they want the network visible.
- **Stale-while-revalidate** — paint the data you have, refresh behind it. Sign: the complaint is flicker on reload.

"Feel instant" supports optimistic UI.

Rewritten prompt: "On save, update the list locally and show the item immediately. Roll the row back and surface the error if the request fails. Prototype a version that waits on the server, and recommend the one a person can use without wondering whether the click landed. Show a screenshot of the list right after the click, and a recording of the rollback when the request fails."

Rough request: "the light looks bad, make it more real and moody."

- **Global illumination** — light bounces between surfaces. Sign: shadows should pick up the color of nearby walls.
- **Color grading** — the mood is in the final image, not in a new lamp. Sign: they talk about feel, film, or "moody."
- **Exposure** — how bright the scene reads. Sign: "can't see" or "blown out." Eye adaptation is the timed case: the scene should brighten after a moment in the dark.

"Real" plus "moody" supports one bounce plus a grade. The lamp count stays as it is.

Rewritten prompt: "Add one bounce of global illumination and a cool-shadow, warm-highlight grade. Keep the current lamps. Prototype two exposures and recommend the one that keeps the character readable in the dark corner. Show a screenshot of each exposure next to the current frame."
