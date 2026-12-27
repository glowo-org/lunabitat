---
id: W-029
kind: work
title: New formats and problems set mid-project
summary: The direction of D-031 and D-032 turned into a plan; the code for the new ways of answering is built; the ideas start again with a new agent and the approved prompt.
level: tech
status: active
links: [D-031, D-032, D-011, D-018, W-026]
updated: 2026-12-27
---
**State** (2026-12-27): the first list of ideas and the two problems composed from it are **dropped** by the owner, because the prompt for the ideas was not the approved one. They lie outside the repository, where no agent reads them: `/home/glowo/Programming/lunabitat-nhap/formats-lan-1/`; take nothing from there and do not name it to agents. A **new** agent (Opus, xhigh) starts from `problems/briefs/ideas.md`, changed only where it speaks of blocks (goal, format, setting and time are in it since D-033). Then, as `problems/briefs/README.md` says: the orchestrator's remarks to the same agent, the list to the owner in Vietnamese with the situation of every checkpoint and without solutions, the owner picks. The order of the ways of answering is in D-031. Open: how many problems start mid-project (recommended: no fixed share, about one per new block that has a model or data to dissect); whether a step scored in a unit takes submissions after it is accepted, until the learner ends the attempt (A, recommended) or not (B, as now): **not answered, do not build A**.

**What the code needs** (S, M, L is the size). The owner, 2026-12-26: what a problem needs is built and tried before an agent composes it, and they are told what changed.
- **Built**: *answers on a figure* (`on_<field>`, `within_<field>`, `draw.Handles`: points, sliders, arrows; `web/src/lib/Place.svelte`; `ref.py` may judge from the learner's own last step); *scores in a unit* with mark, direction and the learner's best (`web/src/lib/score.ts`); *turn by turn, code* (`system.py`, `act(x)`, many games per test, the system out of the solution's reach). *lines to mark* (`marks_<field>`, `Marks.svelte`), judged all together; *edit in place* (`base.py`, `max_changed_lines`, `judge/edits.py` and `web/src/lib/edits.ts` with the same cases). Scratch problems that use them: `data/drafts/formats-1/` (`place-demo`, `mark-demo`, `edit-demo`) with their walks; worth a place in the repository, checked by CI, once the pilots are in.
- *Turn by turn, by hand* (L): a table for seed and turns (the only migration here), one endpoint per turn that replays them in Python, a page; the finished game becomes a submission, so it can be judged again.
- *Files of a step* (S): `files/` served by the route that serves samples, under the same lock.
- *Resubmitting and steps that use each other* (L): `submitToAttempt` for an earlier step, "to run again" derived, and the worker hands the earlier step's accepted answer to the judge.
- *Breaking a solution*: none; later a helper that bounds the check in time.
- `verify` tries the lazy ways of each format: all points at 0 or on a line, everything marked, nothing changed, a player that never explores.

By D-011 each of the rest waits for the problem that needs it. A scored checkpoint without an upper limit takes no more submissions once it is accepted (D-032 opens only problems whose steps lean on each other): asked on 2026-12-26: A, such a step takes submissions until the learner ends the attempt, and the best counts (recommended); B, as it is now. **Not answered yet: do not build A**.

**Prompts of the pilots**: made with `brief.py fill` from `compose.md`, `compose-lessons.md`, `compose-phase2.md`, with `data/drafts/formats-1/add-to-compose.md` and `add-to-phase2.md` set apart as additions; the owner is told both before the first pilot goes out. The ideas: `data/drafts/ideas-2/brief.md`, made again on 2026-12-27 from `ideas.md` with the lines of D-033, and given to a new agent (Opus, xhigh) the same day, on the owner's yes; its list, revised once after the orchestrator's remarks, is `data/drafts/ideas-2/ideas.md`: 18 problems, three for each way of answering and each kind. The owner picked the first six (2026-12-27, "soạn sáu bài ★"), which need no new code, and they are being composed (`data/drafts/formats-2/agents.txt`, read it first): `where-to-draw-the-line`, `what-does-this-filter-do`, `one-dog-one-box`, `stripes-that-are-not-there`, `better-twice-worse-together`, `the-error-has-a-shape`. Who did what: `agents.txt` there. On 2026-12-27 five of the six are on the branch `claude/new-formats` (not pushed) in both languages, `stripes-that-are-not-there` is in review; the hints of all six wait for their review, and the whole bank is verified before anything is pushed.

**Small, found on the way**: the monospace font of the web (`--mono` in `web/src/app.css`) falls to DejaVu Sans Mono on the owner's desktop, which has no "ố": a Vietnamese heading over a list to mark shows the accent beside the letter. The one list so far avoids the word; a font that has the letters is a choice of design, to be proposed.

**Then**: rules for each format in `compose.md`, `compose-review.md`, `ideas.md`, `AUTHORING.md` and `verify`, proposed with the first pilot that passed the owner.
