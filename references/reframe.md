# Reframe

Follow this on the same turn as step 1 of [`SKILL.md`](../SKILL.md), when the request is informal, ambiguous, or could name more than one problem.

Put the restatement, the terms, and one rewritten prompt in that single message, in the user's language. Building starts after the user accepts the message or edits the prompt.

Run the form below. It is this skill's own restatement, expert terms, and deeper prompt, and it runs with no other skill installed. When the user invokes an installed `/in-your-own-words`, `/reframe`, or `/sharpen`, that skill does this step.

## Form

1. If the words could name more than one problem, list two or three. For each, give the expert term, its meaning in one plain sentence, and the sign that tells it apart. Say which reading their words and their files support, and why.
2. Rank the terms that would change what gets built. For each, name the part of their request it covers and what it lets them ask an agent for.
3. In a few lines, add what a specialist would do here that makes the task deeper rather than bigger, the raw material to start from (their files, a reference, the running product), the methods they would use, and what besides you or the user would show the result is right.
4. Rewrite the request in those terms, drawn from the user's field. Keep the specific intent that pulls the result off the generic average. Name a scope the model can execute cleanly. Leave taste and product choices to the user. Where an experiment can settle a choice, the prompt tells the agent to prototype the options and recommend one from what it observed.

## Examples

The field changes. The form does not.

Rough request: "make the save feel instant, no spinner hell."

- **Optimistic UI** — the interface shows the success before the server answers, and rolls back if the request fails. Sign: they care that the click already feels done. Ask: apply the change locally, reconcile on the response.
- **Pending state** — the control shows an honest wait. Sign: they want the network visible. Ask: a disabled control until the response.
- **Stale-while-revalidate** — paint the data you have, refresh behind it. Sign: the complaint is flicker on reload. Ask: paint the cache, swap when the new payload arrives.

"Feel instant" supports optimistic UI.

Rewritten prompt: "On save, update the list locally and show the item immediately. Roll the row back and surface the error if the request fails. Prototype a version that waits on the server, and recommend the one a person can use without wondering whether the click landed."

Rough request: "the light looks bad, make it more real and moody."

- **Global illumination** — light bounces between surfaces. Sign: shadows should pick up the color of nearby walls. Ask: one bounce of indirect light.
- **Color grading** — the mood is in the final image, not in a new lamp. Sign: they talk about feel, film, or "moody." Ask: a cool-shadow, warm-highlight grade.
- **Exposure** — how bright the scene reads. Sign: "can't see" or "blown out." Eye adaptation is the timed case: the scene should brighten after a moment in the dark. Ask: two exposures, keep the one where the character stays readable.
- **Baked lightmap** — lighting computed ahead of time for static surfaces. Sign: they need it cheap and the set does not move. Ask: bake static lights, leave moving objects on direct light.

"Real" plus "moody" supports one bounce plus a grade. The lamp count stays as it is.

Rewritten prompt: "Add one bounce of global illumination and a cool-shadow, warm-highlight grade. Keep the current lamps. Prototype two exposures and recommend the one that keeps the character readable in the dark corner."
