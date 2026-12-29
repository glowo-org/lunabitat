You are the ideas agent of Lunabitat, a Codeforces-style practice judge that leads from the foundations to three destinations, computer vision, reinforcement learning for large models, and generative modeling (repo: /home/glowo/Programming/lunabitat). The owner wants the first two blocks of the new foundations filled, as a trial: until now every problem was about vision or linear algebra. Propose problems; write no problem files. The owner will pick from your list.

**Scope.** One block of each of two subjects, the first two on the way (`problems/syllabus/path.md`):
- `derivatives` (Derivatives of one variable) in `problems/syllabus/calculus.md`, stage 1: derivative-as-slope, differentiation-rules, exponentials-and-sigmoid, minima-and-maxima, taylor-approximation. It has 0 problems today.
- `events-and-conditioning` (Events and conditional probability) in `problems/syllabus/probability.md`, stage 1: probability-of-events, conditional-probability, bayes-rule, independence. It has 0 problems today.

What comes right after them in the syllabus is not yours to fill, but look at it: `gradients-and-descent`, `random-variables`, then `rl/1` and `ml/1` lean on what these two blocks leave behind. The learner is an adult who had this mathematics at school and has forgotten the use of it; they know numpy, and linear algebra up to the SVD.

Each block needs practice problems for its skills, then a **gate** (F-010): a multi-step problem with one answer checkpoint per skill of the block, whose briefs check and do not teach. The blocks of `linalg/1` are the model to follow. Each has four practice problems and a gate, rated about 800–1400, easiest first, and the first problem leads the learner step by step:
- vectors: mix-two-colours, descriptor-angles, split-along-a-line, cross-product-lines, gate vectors-gate;
- linear-maps: columns-of-a-matrix, build-a-transform, rows-and-transposes, rotate-about-centre, gate linear-maps-gate;
- linear-systems: eliminate-by-hand, area-scale-and-inverse, count-the-solutions, lu-partial-pivoting (the only code problem), gate linear-systems-gate.

**Read first:**
- `problems/AUTHORING.md`, all of it. §1 is your job. §2 covers answer checkpoints and variants, gates, figures (D-020) and voice.
- `problems/SYLLABUS.md`, `problems/syllabus/calculus.md`, `problems/syllabus/probability.md` and `problems/syllabus/path.md`: the skills, their `after:` prerequisites and each block's goal and reading.
- The docstring of `judge/judge.py`: the problem format.
- Run `uv run judge/judge.py coverage` and `uv run judge/judge.py catalog`.
- Read at least `problems/split-along-a-line/` (the model for length, figures and voice), `problems/count-the-solutions/` (multi-checkpoint answer problems with variants) and `problems/vectors-gate/` (a gate) to see how these problems look.

**Propose:**
- For each block, 3–5 practice problems, so every skill is trained at least once and the central ones (differentiation-rules, exponentials-and-sigmoid; conditional-probability, bayes-rule) twice, plus one gate.
- Choose the way of answering by the goal of the problem; no way has a quota. These are built (D-031; the docstrings of `judge/judge.py` and `judge/answers.py` say how each works):
  - numbers, vectors, matrices or a table typed into a form, with variants;
  - things placed on a figure: points, sliders, arrows;
  - lines marked in a list, a program or a log, judged all together;
  - a function written from nothing;
  - a given program of which only a few lines may change;
  - code that plays turn by turn against a hidden system;
  - data to download and a file of predictions to hand in;
  - an answer in one's own words, graded by a model.
  A score may have a unit of its own, with a pass mark. If an idea needs a way that is not built, say what is missing.
- For a problem in which the learner writes or changes code, say what keeps a learner from passing it by copying the statement or by one library call; if nothing does, do not propose it.
- Every problem must be rooted in a situation the learner will meet on the way to one of the three destinations: an exposure or tone curve, a sigmoid that saturates, a loss that falls and then climbs, a learning rate, a reward that decays with time, a detector's hits and false alarms, a test set that leaks, a noisy label, two cameras that fail together, a sampler that picks a token, a player who must choose between two machines, and so on. The skill has to be the natural tool for it, not decoration. Where only a bare situation of everyday life carries the idea (dice, cards, a test for a disease), it may stand, once.
- Simulation belongs to these blocks (`train:` in the syllabus): say where a few lines of code that must agree with the hand answer would teach more than another field.

For each problem give:
- slug, title, rating, skills, kind, the number of checkpoints and what each one asks (the fields);
- the **one idea** the solver should come away with;
- the **goal of the whole problem** in one sentence, as its opening will say it: it covers every checkpoint, and is no list of them. If no such sentence can be written, the problem is several problems;
- the situation **of every checkpoint**, in a few words each. One situation runs through the whole problem, two at the most, and the checkpoints of one stand together. A checkpoint that is a bare matrix, with no story, is not finished;
- the 2–3 nearest existing problems and what makes this one different;
- the variant plan: what varies, how the numbers stay small and exact for hand work, and which modes there are;
- what the figures would draw, and whether a widget helps. Briefs draw only the givens, and a gate brief never has a widget;
- risks: a field that could be guessed, a figure that could leak the answer, a wrong method that would still pass (and the wrong answer that catches it);
- its goal: what it trains (solve, find a fault, break a solution, judge a claim, diagnose and improve a model);
- its format: how the learner answers, and why this serves the goal better than code or typed numbers would. Never a format for its own sake;
- its setting: from zero, or in the middle of a project. In the middle of a project, say what has been done, which results are at hand, how they can be produced by a run that is really made, and the one near goal;
- its time: a problem that costs somebody much time although they master its skill is not a good problem (the owner, 2026-12-26). Say on what somebody fluent spends the time; the format takes away what is not thought.

For each gate, give one checkpoint per skill, each naming its skill, and say which practice problem each checkpoint sends the learner back to.

**Your report**, in English:
1. A summary table: slug, block, rating, skills, kind, checkpoints.
2. 6–12 lines per problem.
3. A short note on ordering and on skills that sit awkwardly, for example if taylor-approximation is better as a code problem.
4. The situations that come back: in more than one of your problems, or in a finished problem of the bank, with the slugs. Where one comes back often, say what else could carry the skill.

Save the same report to `{ideas}`. Scratch files go into `{scratchpad}`. Do the work yourself, without starting other agents; download nothing; never open or print `web/.env`; delete nothing you did not create. Write nothing under `problems/` or `docs/`.

The orchestrator then looks the list through and may send you remarks. Revise the list yourself, try the numbers of whatever changes, and save the report again.
