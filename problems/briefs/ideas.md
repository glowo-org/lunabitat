You are the ideas agent of Lunabitat, a Codeforces-style practice judge for computer vision and the maths under it (repo: /home/glowo/Programming/lunabitat). The owner wants the next two linear-algebra blocks filled. Propose problems; write no problem files. The owner will pick from your list.

**Scope.** Blocks 4 and 5 of `problems/syllabus/linalg.md`:
- `orthogonality` (Bases, change of basis and orthogonality): basis-and-dimension, change-of-basis, orthogonal-matrices, gram-schmidt. It has 0 problems today.
- `least-squares` (Least squares): least-squares, projection-matrix, qr-least-squares, regularized-least-squares. Its only problem is the CV problem `lucas-kanade` (1600, code), which uses least-squares inside optical flow. `ransac-line` (CV, 1400) trains total-least-squares.

Each block needs practice problems for its skills, then a **gate** (F-010): a multi-step problem with one answer checkpoint per skill of the block, whose briefs check and do not teach. Blocks 1–3 are the model to follow. Each has four practice problems and a gate, rated about 800–1400, easiest first, and the first problem leads the learner step by step:
- vectors: mix-two-colours, descriptor-angles, split-along-a-line, cross-product-lines, gate vectors-gate;
- linear-maps: columns-of-a-matrix, build-a-transform, rows-and-transposes, rotate-about-centre, gate linear-maps-gate;
- linear-systems: eliminate-by-hand, area-scale-and-inverse, count-the-solutions, lu-partial-pivoting (the only code problem), gate linear-systems-gate.

**Read first:**
- `problems/AUTHORING.md`, all of it. §1 is your job. §2 covers answer checkpoints and variants, gates, figures (D-020) and voice.
- `problems/SYLLABUS.md` and `problems/syllabus/linalg.md`: the skills, their `after:` prerequisites and each block's goal and reading.
- The docstring of `judge/judge.py`: the problem format.
- Run `uv run judge/judge.py coverage` and `uv run judge/judge.py catalog`.
- Read at least `problems/columns-of-a-matrix/` (the model for figures and voice), `problems/count-the-solutions/` (multi-checkpoint answer problems with variants and `up_to: span`) and `problems/linear-systems-gate/` (a gate) to see how these problems look.

**Propose:**
- For each block, 3–5 practice problems, so every skill is trained at least once and the central ones (change-of-basis, least-squares) twice, plus one gate.
- At most one code problem per block, like lu-partial-pivoting; the rest are answer checkpoints with variants. For a code problem, say what keeps a learner from passing it by copying the statement or by one library call; if nothing does, do not propose it.
- Every problem must be rooted in a vision situation the learner will meet: a camera frame and a world frame, a rotation matrix that drifted and must be re-orthonormalised, line or plane fitting, image alignment, colour or descriptor bases, calibration, regularised fitting of noisy data, and so on. The skill has to be the natural tool for it, not decoration.

For each problem give:
- slug, title, rating, skills, kind, the number of checkpoints and what each one asks (the fields);
- the **one idea** the solver should come away with;
- the **goal of the whole problem** in one sentence, as its opening will say it: it covers every checkpoint, and is no list of them. If no such sentence can be written, the problem is several problems;
- the CV situation **of every checkpoint**, in a few words each. One situation runs through the whole problem, two at the most, and the checkpoints of one stand together. A checkpoint that is a bare matrix, with no story, is not finished;
- the 2–3 nearest existing problems and what makes this one different;
- the variant plan: what varies, how the numbers stay small and exact for hand work, and which modes there are;
- what the figures would draw, and whether a widget helps. Briefs draw only the givens, and a gate brief never has a widget;
- risks: a field that could be guessed, a figure that could leak the answer, a wrong method that would still pass (and the wrong answer that catches it).

For each gate, give one checkpoint per skill, each naming its skill, and say which practice problem each checkpoint sends the learner back to.

**Your report**, in English:
1. A summary table: slug, block, rating, skills, kind, checkpoints.
2. 6–12 lines per problem.
3. A short note on ordering and on skills that sit awkwardly, for example if qr-least-squares is better as a code problem.
4. The situations that come back: in more than one of your problems, or in a finished problem of the bank, with the slugs. Where one comes back often, say what else could carry the skill.

Save the same report to `{scratchpad}/ideas-blocks-4-5.md`. Write nothing under `problems/` or `docs/`.

The orchestrator then looks the list through and may send you remarks. Revise the list yourself, try the numbers of whatever changes, and save the report again.
