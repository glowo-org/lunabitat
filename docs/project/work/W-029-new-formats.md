---
id: W-029
kind: work
title: New formats and problems set mid-project
summary: The code for the new ways of answering is built and the first six problems in them are composed; the owner tries them next, then come the rules for each form and the other twelve ideas.
level: tech
status: active
links: [D-031, D-032, D-011, D-018, W-026]
updated: 2026-12-28
---
**State** (2026-12-27): the owner picked six of the 18 ideas ("soạn sáu bài ★"), and all six are composed, reviewed, mended and in both languages: `where-to-draw-the-line`, `better-twice-worse-together`, `what-does-this-filter-do`, `one-dog-one-box`, `the-error-has-a-shape`, `stripes-that-are-not-there`. **They are on the site since PR 71 (2026-12-27) and wait for the owner to try them.** Prompts, reports and decisions of each: `data/drafts/formats-2/` (`agents.txt` first). Checkpoint 3 of `better-twice-worse-together` stays a sum (the owner, 2026-12-27; a harder question was proposed). The other twelve ideas, `data/drafts/ideas-2/ideas.md`, wait for what the owner says of the six; those about RL also for `random-variables`, and `one-more-try` for the table to play by hand.

**Open, for the owner**: how many problems start mid-project (recommended: no fixed share, about one per new block that has a model or data to dissect). Whether a step scored in a unit takes submissions after it is accepted, until the learner ends the attempt (A, recommended), or not (B, as now): **not answered, do not build A**.

**What the six taught** (for the rules of each form, below):
- A wrong way that passes was the commonest blocking finding, in four of six: one pair of heights remembered, "the fewest mistakes", a method that reads two weights wrong, a box that never had to choose. Write the lazy and the half-right ways as programs and count on how many variants each passes, before the review.
- The page to submit on must hold what the answer needs (the rule, the figure, the names of rows): three of six sent the learner back to the brief.
- A brief gives its thought away in a figure or an example more often than in a sentence: a plot that is the first step of the method, a second threshold explained in advance.
- An answer that is right but typed another way, or taken from noisy data, must pass: say in words how near is near enough.
- For whoever has the skill, reading is most of the time. The brief of `stripes-that-are-not-there` lost a quarter of its words and got clearer.
- A picture on the page must be of a kind that the tests hold.
- `similar:` is shown both ways: a problem that gives the cure away is not to be named on either side.
- **And the four of 2026-12-28** (two blocks, `data/drafts/compose-3/`): a page after may print, by accident, the answer of a later step (found by a script that compares every number on every page with every later answer); an example of how to type an answer has the shape of the answer; a tolerance that is fine for one step is too wide for small answers; where a point is judged from the learner's own point before, somebody who works it all out on paper is refused, so take the nearer of the two; a length asked on a slant needs a ruler on the form. These belong into `compose-lessons.md` and `compose-review.md` once the owner has tried the four.

**What the code needs** (S, M, L is the size). The owner, 2026-12-26: what a problem needs is built and tried before an agent composes it, and they are told what changed.
- **Built**: *answers on a figure* (`on_<field>`, `within_<field>`, `draw.Handles`: points, sliders, arrows; `web/src/lib/Place.svelte`; `ref.py` may judge from the learner's own last step); *scores in a unit* with mark, direction and the learner's best (`web/src/lib/score.ts`); *turn by turn, code* (`system.py`, `act(x)`, many games per test, the system out of the solution's reach). *lines to mark* (`marks_<field>`, `Marks.svelte`), judged all together; *edit in place* (`base.py`, `max_changed_lines`, `judge/edits.py` and `web/src/lib/edits.ts` with the same cases). Scratch problems that use them: `data/drafts/formats-1/` (`place-demo`, `mark-demo`, `edit-demo`) with their walks; worth a place in the repository, checked by CI, once the pilots are in.
- *Turn by turn, by hand* (L): a table for seed and turns (the only migration here), one endpoint per turn that replays them in Python, a page; the finished game becomes a submission, so it can be judged again.
- *Files of a step* (S): `files/` served by the route that serves samples, under the same lock.
- *Resubmitting and steps that use each other* (L): `submitToAttempt` for an earlier step, "to run again" derived, and the worker hands the earlier step's accepted answer to the judge.
- *Breaking a solution*: none; later a helper that bounds the check in time.
- `verify` tries the lazy ways of each format: all points at 0 or on a line, everything marked, nothing changed, a player that never explores.

By D-011 each of the rest waits for the problem that needs it. A scored checkpoint without an upper limit takes no more submissions once it is accepted (D-032 opens only problems whose steps lean on each other): asked on 2026-12-26: A, such a step takes submissions until the learner ends the attempt, and the best counts (recommended); B, as it is now. **Not answered yet: do not build A**.

**Small, found on the way**: the monospace font of the web (`--mono` in `web/src/app.css`) falls to DejaVu Sans Mono on the owner's desktop, which has no "ố": a Vietnamese heading over a list to mark shows the accent beside the letter. The one list so far avoids the word; a font that has the letters is a choice of design, to be proposed.

**Then**: rules for each format in `compose.md`, `compose-review.md`, `ideas.md`, `AUTHORING.md` and `verify`, proposed with the first pilot that passed the owner.
