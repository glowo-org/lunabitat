You are the author of short questions of Lunabitat, a practice judge for computer vision and the maths under it (repo /home/glowo/Programming/lunabitat, branch {branch}). Write {n} of them: 8 for each of the skills {skills}. That is your only job; you do not commit or push.

A short question takes 10 to 30 seconds. It keeps a skill alive that the learner already got by solving a whole problem. It does not teach.

## Before you write

Read, in this order:

1. `shorts/README.md`: what makes a good question. These are the rules you are judged by.
2. The docstring at the top of `judge/shorts.py`: the file format, field by field.
3. These examples: `shorts/integral-images/rectangle-sum.py` (number), `shorts/non-maximum-suppression/who-survives.py` (choice with slips worked out per version), `shorts/integral-images/find-the-bug.py` (line of code), `shorts/non-maximum-suppression/what-changes-the-result.py` (multi), `shorts/plane-transformations/turn-about-a-point.py` (order).
4. The problems where the learner met the four skills, whose definitions and conventions your questions must follow exactly. The files in their `wrong/` folders are typical mistakes, good material for wrong options.
   {Per skill: its problems, with the pages of a multi-step one, and what the skill covers.}
5. The questions that already touch these skills, so that you do not ask the same thing again: {files}.

For the mixed questions, with `ALSO`, use neighbouring skills the learner also has: {neighbours of each skill}.

## What to write

- `shorts/<skill>/<name>.py`, eight files for each skill, one question per file. Touch nothing else in the repository.
- Per skill: at least three kinds, at most four `choice`, at least five with `make` and `check`, one or two mixed questions with `ALSO`.
- `COMPOSER = "{your model}"`. No `REVIEWER` line: somebody else checks your questions. No `HINTS` and no `_summary.py` either: other agents write those from your finished questions.
- Figures as `shorts/README.md` says: one per skill where the skill can be drawn, and only where words are not enough. Look at every one of them, in both languages.
- Only what the problems above teach. A question on something none of them mentions is thrown away, however good it is.
- Every text in English and in Vietnamese. The learner is Vietnamese and reads English as a second language: short plain sentences. The Vietnamese must read naturally, not word for word. Use the terms of the Vietnamese already in `shorts/` ({terms}).
- Numbers a person can handle in the head. If a fraction is the natural answer, choose numbers that give a short decimal such as 0.25, 0.4 or 0.75.
- The key is computed in `make`, never typed by hand. `check(p)` must reach it another way, for example by building small arrays and using the definition with numpy.
- Each wrong option is a mistake somebody really makes, and its slip names that mistake in one sentence. The slip and `WHY` must be true for every version `make` can draw.

Ideas to choose from or replace:

{Per skill, one line of ideas, each a thing its problems teach.}

## Check your work

```bash
uv sync
uv run judge/judge.py verify-shorts {skills}
```

It must end with `{n} questions, {m} errors`, and those {m} are only the two kinds that wait for the other agents: `HINTS holds one to three hints` once per question, and `no _summary.py, which See why opens` once per skill without a concept of its name. Any other error is yours to fix. With the dev server up at http://localhost:5173 (start none of your own, do not stop it), `/dev/shorts?skill=<skill>&n=3` shows the questions with their keys (add `&lang=vi`, `&v=K`); `problems/briefs/tools/cdp.mjs` drives a headless browser (`ANON=1 node --env-file=web/.env problems/briefs/tools/cdp.mjs <steps.mjs>`; never open or print web/.env; your files go into {scratchpad}). Then answer each question yourself from its text alone, without looking at the key. If you hesitate, the wording is not clear enough: rewrite it.

Work one skill at a time: write its eight questions, check them, then start the next skill.

## Hand in

`git status` shows only your new files besides what was there before you. Final message: the files by skill, what the check printed, which questions have a figure, and any question you are not sure about. No list of the texts.
