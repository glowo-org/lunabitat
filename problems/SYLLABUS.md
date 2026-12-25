# Syllabus

What Lunabitat trains, and the one vocabulary of skills that problems declare (D-013). It is one file per subject in `problems/syllabus/`: `cv.md` (computer vision), `linalg.md` (linear algebra), and four drafts the owner has not approved (D-024): `signals.md`, `calculus.md`, `probability.md` and `ml.md`; `signals.md` and `ml.md` hold ten skills moved out of `cv.md`. New maps of all eleven subjects (D-025), in stages and with names of their own (D-027), replace these files under W-027; until the owner approves them, this is the format and these are the names. Every `skills:` entry in a `problem.md` (or `checkpoint.md`) must be a skill id from one of them, or `judge.py verify` fails. Add a skill there before a problem uses it. Rename one only together with every problem that uses it. Ids are unique across all subjects, so a skill can move between files without touching a problem.

`uv run judge/judge.py coverage` shows how many problems train each skill, so a skill with none is a gap waiting for a problem. `uv run judge/judge.py catalog` lists every problem on one line. How problems get written: `problems/AUTHORING.md`.

## Format

Parsed by `judge/catalog.py`. The subject id is the file name.

- `## id — Title` starts a topic. CV topics end with `· tier N`, which the parser still asks for (it goes with W-027, D-026). A topic of another subject is a block (F-010): a few skills learnt together.
- A block's own lines, before its skills:
  - `goal: …` (required for a block): what the learner can do once the block is done.
  - `read: …`: where to read about it; Lunabitat has no lectures.
  - `gate: <slug>`: the problem that checks the whole block, once it is written. It marks the block as learnt and counts for nothing else: it is no practice of the skills it checks (`coverage` leaves it out), and says nothing about their memory.
- `- id: what it is` is a skill. It may end with `· after: a, b`: the skills to learn first, from any subject. Verify checks that every id exists and that the prerequisites have no cycle.
- Other lines are free text.
