---
id: W-029
kind: work
title: New formats and problems set mid-project
summary: The direction of D-031 and D-032 turned into a plan; the code for the new ways of answering is built; the ideas start again with a new agent and the approved prompt.
level: tech
status: active
links: [D-031, D-032, D-011, D-018, W-026]
updated: 2026-12-26
---
**State** (2026-12-26, late evening): the first list of ideas and the two problems composed from it are **dropped** by the owner, because the prompt for the ideas was not the approved one. They lie outside the repository, where no agent reads them: `/home/glowo/Programming/lunabitat-nhap/formats-lan-1/`; take nothing from there and do not name it to agents. A **new** agent (Opus, xhigh) starts from `problems/briefs/ideas.md`, changed only where it speaks of blocks, with the approved paragraph on goal, format and setting. Then, as `problems/briefs/README.md` says: the orchestrator's remarks to the same agent, the list to the owner in Vietnamese with the situation of every checkpoint and without solutions, the owner picks. The order of the ways of answering is in D-031. Open: how many problems start mid-project (recommended: no fixed share, about one per new block that has a model or data to dissect); whether a step scored in a unit takes submissions after it is accepted, until the learner ends the attempt (A, recommended) or not (B, as now): **not answered, do not build A**.

**Checked in the code** (2026-12-26)
- *Break a solution* needs no new code: a scratch problem whose `solve()` returns the input and whose `check.py` validates it and runs the right and the wrong version passed `verify` and `run`. `check()` runs in the judge's own process without a time limit, so the page must bound the size of the input. 283 `wa_*.py` over 72 code steps to draw from.
- *Answer on a figure* can feed the hidden inputs of an existing vector field (`f:<name>:<i>` in `SubmitForm.svelte`), so the submission and variants stay as they are. To add: the widget in the form, a tolerance per field (today one per checkpoint), a result per entry (today one per field), the same picture on the result page.
- *Turn by turn, code*: `runner.py` and `_run` already talk in JSON lines over a pipe. A solution gets `act(x)`; the runner sends an "ask" and waits; the system lives in the judge's process, out of the solution's memory (IS-002). *By hand*: the web stores the seed and the actions, and replays them in Python for each turn: about 120 ms on the Pi with numpy.
- *Scores*: only `correct / total` with `need`. To add: value, unit, direction, pass mark, personal best.
- *Files handed out*: only sample `.npz` and `inputs.npz`. To add: a folder of files per checkpoint.
- *Resubmitting*: `submitToAttempt` takes `a.current` alone, and `passed` counts AC checkpoints from the first. "To run again" can be derived: a later AC of a step that another one uses, newer than that one's AC. `uses:` is not built (R-001).

**What the code needs** (S, M, L is the size). The owner, 2026-12-26: what a problem needs is built and tried before an agent composes it, and they are told what changed.
- **Built**: *answers on a figure* (`on_<field>`, `within_<field>`, `draw.Handles`: points, sliders, arrows; `web/src/lib/Place.svelte`; `ref.py` may judge from the learner's own last step); *scores in a unit* with mark, direction and the learner's best (`web/src/lib/score.ts`); *turn by turn, code* (`system.py`, `act(x)`, many games per test, the system out of the solution's reach). *lines to mark* (`marks_<field>`, `Marks.svelte`), judged all together; *edit in place* (`base.py`, `max_changed_lines`, `judge/edits.py` and `web/src/lib/edits.ts` with the same cases). Scratch problems that use them: `data/drafts/formats-1/` (`place-demo`, `mark-demo`, `edit-demo`) with their walks; worth a place in the repository, checked by CI, once the pilots are in.
- *Turn by turn, by hand* (L): a table for seed and turns (the only migration here), one endpoint per turn that replays them in Python, a page; the finished game becomes a submission, so it can be judged again.
- *Files of a step* (S): `files/` served by the route that serves samples, under the same lock.
- *Resubmitting and steps that use each other* (L): `submitToAttempt` for an earlier step, "to run again" derived, and the worker hands the earlier step's accepted answer to the judge.
- *Breaking a solution*: none; later a helper that bounds the check in time.
- `verify` tries the lazy ways of each format: all points at 0 or on a line, everything marked, nothing changed, a player that never explores.

By D-011 each of the rest waits for the problem that needs it. A scored checkpoint without an upper limit takes no more submissions once it is accepted (D-032 opens only problems whose steps lean on each other): asked on 2026-12-26: A, such a step takes submissions until the learner ends the attempt, and the best counts (recommended); B, as it is now. **Not answered yet: do not build A**.

**The owner, 2026-12-26**: whoever masters the skill must be fast; the format takes away what is not thought. It stands in the prompts of the pilots from the second on (`data/drafts/formats-1/1-lessons.md`) and is to go into `compose.md`, `compose-review.md` and `ideas.md`; the reviewers time each checkpoint.

**Then**: rules for each format in `compose.md`, `compose-review.md`, `ideas.md`, `AUTHORING.md` and `verify`, proposed with the first pilot that passed the owner.
