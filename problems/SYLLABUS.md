# Syllabus

What Lunabitat trains, and the one vocabulary of skills that problems declare (D-013): the learning maps, one file per subject in `problems/syllabus/`, and the way through them in `path.md` beside them. Three destinations (`cv`, `rl`, `generative`), seven foundations they stand on (`linalg`, `calculus`, `probability`, `signals`, `ml`, `deep-learning`, `language-models`), and `bits-and-bobs`, a drawer of good things that lie on no way (D-025). The subjects are listed in this order everywhere: `SUBJECTS` in `judge/catalog.py`, and the same list with the names the web shows in `web/src/lib/subjects.ts`.

Every `skills:` entry in a `problem.md` (or `checkpoint.md`) must be a skill id from one of these files, or `judge.py verify` fails. Add a skill there before a problem uses it. Rename one only together with every problem, short question, summary and concept link that uses it. Ids are unique across all subjects, so a skill can move between files without touching a problem.

- `uv run judge/judge.py coverage [subject…]` shows how many problems train each skill, so a skill with none is a gap waiting for a problem.
- `uv run judge/judge.py catalog` lists every problem on one line.
- `uv run judge/judge.py syllabus` prints the maps as JSON, as the roadmap page reads them.

How problems get written: `problems/AUTHORING.md`.

## Format

A subject is cut into stages, a stage into blocks, a block into skills (D-027). Parsed and checked by `judge/catalog.py`; the subject id is the file name.

```
# Linear algebra (`linalg`)

kind: foundation
serves: who leans on it, and for what
aim: what the learner can do at the end of its core stages

## 1 — Vectors, matrices and linear systems
kind: core
needs: none
goal: what the learner can do at the end of the stage
read: what to read about it

### vectors-and-dot-products — Vectors and dot products
goal: what the learner can do once the block is done
train: what its problems look like
gate: vectors-gate
- dot-product: what one can do or see with it, in one line · after: linear-combinations
```

- **Subject** (`# Title (`id`)`): `kind:` is `destination` or `foundation`; `aim:`; a foundation also `serves:`.
- **Stage** (`## 1 — Title`, numbered 1, 2, 3, …): a long leg of the way. Elsewhere it is named `linalg/1`.
  - `kind:` is `core`, or for a branch, which nobody has to take, `deep` (goes deeper into the subject), `niche` (one line of its research) or `crossing` (where subjects meet).
  - `needs:` names the stages to have done before, from any subject (`linalg/1, calculus/1`), or `none`. One of the same subject is not implied.
  - `goal:` and `read:`; Lunabitat has no lectures.
- **Block** (`### id — Title`): 3 to 6 skills learnt together, with `goal:` and `train:` before them.
  - `gate: <slug>`: the problem that checks the whole block, once it is written, with one checkpoint for each of its skills. It marks the block as learnt and counts for nothing else: it is no practice of the skills it checks (`coverage` leaves it out), and says nothing about their memory.
- **Skill** (`- id: what it is`): it may end with `· after: a, b`, the skills it builds on directly, from any subject.
- Other lines are free text; one that starts with `- ` is always read as a skill.

`bits-and-bobs.md` has no `kind:`, no `aim:` and no stages: its blocks are groups, with any number of skills and no gate. Its skills may build on the maps; nothing on the maps may build on it.

## The way

`path.md` tells which stages to take in which order. The roadmap page reads it to say which block to go on with. What counts for the machine is one table, the one with the columns `Step` and `Stages`: every row is a step, and the stages its `Stages` cell names in backquotes (`` `rl/1` + `linalg/1` ``) are taken in the order they stand there. It holds every core stage once, after the stages it needs, and no branch. All the rest of the file is for reading.

## What verify checks

Ids are there once; every prerequisite and every needed stage exists, and neither go round in a circle; blocks have 3 to 6 skills; the lines above are there and in their place; nothing builds on Bits & Bobs; the way is complete and in order; a gate is a problem with one checkpoint for each skill of its block.
