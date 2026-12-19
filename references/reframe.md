# Reframe

Follow this on the same turn as step 1 of [`SKILL.md`](../SKILL.md), when Detect has marked the request underspecified.

This form is the step. It runs with no other skill installed. When the user invokes an installed `/in-your-own-words`, `/reframe`, or `/sharpen`, still run this form in the same message. That skill may add; this form stays.

The user-facing message is short. It holds, in the user's language: the restatement, two or three field terms, the reading their words and files support, one rewritten prompt, and one line asking them to accept or edit. Building starts after the user accepts that message or edits the prompt.

## Form

1. If the words could name more than one problem, list two or three. For each, give the expert term and its meaning in one plain sentence. A field term is a word from the user's craft. Say which reading their words and their files support.
2. Rewrite the request in those terms. The rewritten prompt carries the goal, a check that can pass or fail, and the proof to show. Leave the how to the agent. Leave taste and product choices to the user. Where two readings still change the build, the prompt tells the agent to prototype those options and recommend one from what it observed.

## Examples

The field changes. The form does not.

Rough request: "make the save feel instant, no spinner hell."

You want save to feel done on the click, with no spinner wait.

- **Optimistic UI** — the screen shows success before the server answers, and rolls back if the request fails.
- **Pending state** — the control shows an honest wait.
- **Stale-while-revalidate** — the screen paints the data it has, then refreshes.

"Feel instant" supports optimistic UI.

Rewritten prompt: "On save, show the item immediately and roll it back if the request fails. Done when a person can use the list without wondering whether the click landed. Show a screenshot right after the click, and a recording of the rollback when the request fails."

Reply yes, or edit the prompt.

Rough request: "the light looks bad, make it more real and moody."

You want the scene to feel more real and more moody.

- **Global illumination** — light bounces between surfaces, so shadows pick up nearby color.
- **Color grading** — the mood sits in the final image, not in a new lamp.
- **Exposure** — how bright the scene reads.

"Real" plus "moody" supports one bounce plus a grade.

Rewritten prompt: "Add one bounce of global illumination and a cool-shadow, warm-highlight grade. Keep the current lamps. Done when the character stays readable in the dark corner. Show a screenshot of each exposure next to the current frame."

Reply yes, or edit the prompt.
