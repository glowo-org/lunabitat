---
id: W-029
kind: work
title: New formats and problems set mid-project
summary: The direction of D-031 and D-032 turned into a plan; the code notes are checked, the pilots and two questions wait for the owner, nothing is built.
level: tech
status: blocked
links: [D-031, D-032, D-011, D-018, W-026]
updated: 2026-12-26
---
**Waits for**: the list of the ideas agent, then the owner's pick, and how many problems start mid-project (recommended: no fixed share, about one per new block that has a model or data to dissect). No code and no change to an approved brief before that.

**Checked in the code** (2026-12-26)
- *Break a solution* needs no new code: a scratch problem whose `solve()` returns the input and whose `check.py` validates it and runs the right and the wrong version passed `verify` and `run`. `check()` runs in the judge's own process without a time limit, so the page must bound the size of the input. 283 `wa_*.py` over 72 code steps to draw from.
- *Answer on a figure* can feed the hidden inputs of an existing vector field (`f:<name>:<i>` in `SubmitForm.svelte`), so the submission and variants stay as they are. To add: the widget in the form, a tolerance per field (today one per checkpoint), a result per entry (today one per field), the same picture on the result page.
- *Turn by turn, code*: `runner.py` and `_run` already talk in JSON lines over a pipe. A solution gets `act(x)`; the runner sends an "ask" and waits; the system lives in the judge's process, out of the solution's memory (IS-002). *By hand*: the web stores the seed and the actions, and replays them in Python for each turn: about 120 ms on the Pi with numpy.
- *Scores*: only `correct / total` with `need`. To add: value, unit, direction, pass mark, personal best.
- *Files handed out*: only sample `.npz` and `inputs.npz`. To add: a folder of files per checkpoint.
- *Resubmitting*: `submitToAttempt` takes `a.current` alone, and `passed` counts AC checkpoints from the first. "To run again" can be derived: a later AC of a step that another one uses, newer than that one's AC. `uses:` is not built (R-001).

**Pilots**: the four below are the orchestrator's own, not from the ideas agent as M-007 asks (the owner noticed, 2026-12-26). So the ideas agent (Opus, xhigh) lists three per format without seeing these, and the owner picks from both: they said yes on 2026-12-26, to `ideas.md` with a paragraph on goal, format and setting (`data/drafts/ideas-2/brief.md`, git-ignored). The paragraph goes into `problems/briefs/ideas.md` once they approve the result.
1. Answer on a figure: `draw-the-slope` (900, calculus, `derivative-as-slope`): seven points of f' under a loss curve; 30 variants.
2. Break a solution: `break-this-nms` (1200, cv): three broken versions from the bank, one per step, at most six boxes.
3. Turn by turn: `thirty-pulls` (1300, rl, `exploration-and-regret`): by hand first, then code over many hidden machines; score = mean regret. It follows *Which Machine Pays?*.
4. Mid-project, with *mark the place*, *edit in place* and resubmitting: `the-run-that-stalled` (1500, deep learning), on the glyphs of `linear-to-cnn`: a log and curves of a run that was really made; mark three faults in the loop; change two lines at most to reach the mark; look at the data for what is left.

**What the code needs** (read 2026-12-26; S, M, L is the size; nothing built)
- *Fields with an `input:`* (M): `answers.fields` says how a field is filled in, `box` (today), `figure` or `lines`; a tolerance per field; `compare` answers per entry, `feedback.fields[].entries` carries it, `RunResult` and `AnswerView` show it. The submission stays the same JSON, so the worker, the history and variants do not change. Serves answering on a figure and marking lines.
- *Points on a graph* (M): one component that emits its values into the form's inputs, with mouse, finger and arrow keys; its curve and axes come from the problem's `figures.py`. The widgets of the pages have no way out for a value today.
- *Lines to mark* (S on top of the fields): a listing with lines to press; the value is a set (`up_to: order`).
- *Score in a unit* (S): `score` is jsonb, so no migration: `value`, `unit`, `better`, `pass` beside today's four; `Verdict`, `RunResult`, `EntryTable`, `SampleTests` read it; personal best from the history.
- *Edit in place* (S): `base.py` as the starter and `max_changed_lines`, counted in the judge and live in the editor, with a way back to the original. Kind stays `code`.
- *Turn by turn, code* (M): `system.py` in the problem; `ask` and reply between `runner.py` and `_run`; the clock counts the solution alone.
- *Turn by turn, by hand* (L): a table for seed and turns (the only migration here), one endpoint per turn that replays them in Python, a page; the finished game becomes a submission, so it can be judged again.
- *Files of a step* (S): `files/` served by the route that serves samples, under the same lock.
- *Resubmitting and steps that use each other* (L): `submitToAttempt` for an earlier step, "to run again" derived, and the worker hands the earlier step's accepted answer to the judge.
- *Breaking a solution*: none; later a helper that bounds the check in time.
- `verify` tries the lazy ways of each format: all points at 0 or on a line, everything marked, nothing changed, a player that never explores.

The next batch (`gradients-and-descent`, `random-variables`) needs the first two at most; the first RL block needs turn by turn and the score; the rest belongs to the first mid-project problem. By D-011 each waits for the problem that needs it.

**Then**: rules for each format in `compose.md`, `compose-review.md`, `ideas.md`, `AUTHORING.md` and `verify`, proposed with the first pilot that passed the owner.
