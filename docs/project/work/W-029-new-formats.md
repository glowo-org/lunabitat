---
id: W-029
kind: work
title: New formats and problems set mid-project
summary: The direction of D-031 and D-032 turned into a plan; the code notes are checked, the owner picked six pilots; the first is being composed, answering on a figure is being built.
level: tech
status: active
links: [D-031, D-032, D-011, D-018, W-026]
updated: 2026-12-26
---
**The owner picked the six pilots below** (2026-12-26), in this order, each approved before the next: "làm trước 6 bài đó". Under way on the branch `claude/new-formats` (local): the first is composed while answering on a figure is built. State: `data/drafts/formats-1/agents.txt`. Open: how many problems start mid-project (recommended: no fixed share, about one per new block that has a model or data to dissect).

**Checked in the code** (2026-12-26)
- *Break a solution* needs no new code: a scratch problem whose `solve()` returns the input and whose `check.py` validates it and runs the right and the wrong version passed `verify` and `run`. `check()` runs in the judge's own process without a time limit, so the page must bound the size of the input. 283 `wa_*.py` over 72 code steps to draw from.
- *Answer on a figure* can feed the hidden inputs of an existing vector field (`f:<name>:<i>` in `SubmitForm.svelte`), so the submission and variants stay as they are. To add: the widget in the form, a tolerance per field (today one per checkpoint), a result per entry (today one per field), the same picture on the result page.
- *Turn by turn, code*: `runner.py` and `_run` already talk in JSON lines over a pipe. A solution gets `act(x)`; the runner sends an "ask" and waits; the system lives in the judge's process, out of the solution's memory (IS-002). *By hand*: the web stores the seed and the actions, and replays them in Python for each turn: about 120 ms on the Pi with numpy.
- *Scores*: only `correct / total` with `need`. To add: value, unit, direction, pass mark, personal best.
- *Files handed out*: only sample `.npz` and `inputs.npz`. To add: a folder of files per checkpoint.
- *Resubmitting*: `submitToAttempt` takes `a.current` alone, and `passed` counts AC checkpoints from the first. "To run again" can be derived: a later AC of a step that another one uses, newer than that one's AC. `uses:` is not built (R-001).

**Pilots**: the ideas agent (Opus, xhigh, 2026-12-26) listed eighteen problems, three of each kind, numbers tried by script: `data/drafts/ideas-2/ideas.md` (git-ignored; its brief beside it, `ideas.md` with a paragraph on goal, format and setting, which goes into `problems/briefs/` once the owner approves the result). Shown to the owner with four of the orchestrator's own. The six, in this order:
1. `ten-times-is-not-enough` (1200, break a solution): nothing to build.
2. `downhill-on-a-map` (1100, on a figure): opens `gradients-and-descent`. Its third step judges a point from the learner's own last one: settle that, or give the points, before composing.
3. `the-change-that-broke-it` (1500, turns, code).
4. `darker-from-afar` (1000, edit in place), then `too-good-to-be-true` (1200, mark, then edit).
5. `beside-the-object` (1600, mid-project).
`two-pictures-in` (1200, turns by hand) is the first that needs the page for playing.

Of the orchestrator's four, `draw-the-slope` stays as a spare for figures; dropped: `break-this-nms` (five random boxes break it once in fifteen), `thirty-pulls` (thirty pulls by hand cannot tell skill from luck), `the-run-that-stalled` (a weaker `beside-the-object`).

Found on the way: `answers.py` uses a tolerance both absolutely and relative to the value, so dragged points need a distance in figure units, one per field; marks get one verdict for all together, never a count; an edit limits the length of a line as well as their number.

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
