# Checkpoint

Follow this when step 3 of [`SKILL.md`](../SKILL.md) fires: no git baseline, an uncommitted experiment on the tree, or workers on different commits.

1. Initialize or verify git, including when the user does not know git. Say what you did in one plain sentence.
2. Commit the latest verified working state before spawning or redirecting a worker. Cut that commit with [`commits.md`](commits.md).
3. Put every active worker on that commit before giving it a new task.
4. When an experiment breaks the build, return to that commit and continue from the clean tree.

## Swarm

Parallel work is an independent prototype or a module with a single owner. Coupled work stays in one loop, because those workers need the same context.

Raise the number of workers only after the inner loop is green, and only inside the machine and token budget. A local swarm in the tens or hundreds saturates the machine and the usage budget. Grow past a handful once each worker has its own files and runtime evidence is already routine.
