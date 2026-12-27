## Reviewing a new {subject} problem (block `{block}`, M-007, D-022)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`. Lunabitat is a practice judge that leads from the foundations to three destinations: computer vision, reinforcement learning for large models, and generative modeling. The learner knows numpy and linear algebra up to the SVD; calculus and probability they had at school, and have forgotten the use of them. A composer has just written ONE new problem in `problems/<slug>/`: pages in the tutor voice, answer checkpoints with variants (or code), `ref.py`, `wrong/`, `figures.py`. Edit nothing. Report your findings; a fresh agent applies them and then translates the problem into Vietnamese.

### What the problem was meant to be
The owner picked it from the ideas in `{ideas}`; read its section. Where the composer departed from that section, judge whether the change is right. The composer's report explains what it changed, and I will paste it to you.

### Your checklist
- `problems/AUTHORING.md` §3, all of it: duplicate, answer leaks, statement against code, tests, figures and voice, focus, fit.
- §2's rules for answer checkpoints and variants, **Voice**, **Figures** and **Multi-step texts** (the overview is an opening only: no list or count of checkpoints).
- The models for length and for the goal in the opening: `problems/split-along-a-line/`, `problems/rows-and-transposes/`, `problems/rotate-about-centre/`; for a gate, `problems/vectors-gate/`.
- The other models, already reviewed: `problems/columns-of-a-matrix/`, `problems/count-the-solutions/`, `problems/area-scale-and-inverse/`, and `problems/lu-partial-pivoting/` for code.

### How to look
- `uv run judge/judge.py verify <slug>` must pass.
- `uv run judge/judge.py page <slug> --variant N` prints the pages.
- The dev server runs at http://localhost:5173; do not start or stop it. `node web/scripts/proof-sheet.mjs <slug> --v N --out {scratchpad}/review-<slug>` writes a PNG per page; read them. If a PNG is exactly 2008 px tall, run it again with `--height`.
- Look at **at least 6 variants**, chosen for the worst cases: every mode, the smallest and largest numbers, a slope near 0, a chance near 0 or 1.
- Work at least two variants **by hand**, end to end, as the learner would: is the hand work feasible? Are the numbers exact? Does the page say enough to get there?

### Read it first as two learners
Before you look at any concept, read the problem page after page as:
- **One who knows the prerequisites.** Could they give an accepted answer to every step from the pages alone, pressing nothing? Every guess you had to make in your two variants by hand is a finding.
- **One who forgot them.** After two or three sentences of a page, do they know what it teaches and why it matters? After an accepted step, does the page after it leave them with one clear thing, and ready for the next step? Now open the linked concepts: does each bring back what the page leans on?

### Judge
- **Focus**: what is on the page that is not its lesson, a convention, or the task? Quote it.
- **The opening**: does it say the goal of the whole problem, one idea that covers every step and answers the trouble the setting has just shown, in words the setting has prepared? A string of what the steps do is a list in disguise. Is what the opening says one needs to know linked right there?
- **Concepts**: is every link one the lesson needs, or a basic one that somebody at this rating surely knows? Does a page lean on a concept that is missing?
- **A gate**: nothing on its overview and briefs says how to find an answer; no hints, no concept links there, no widget; one slip on every page after, each time another.
- **Answer leaks**:
  - no brief figure or field label draws, labels or lets the learner read off an asked value (from a grid, for instance);
  - fixed example numbers are no variant's values, and no example of how to type an answer is the answer of a variant, up to sign;
  - a field with few possible values can be guessed: ask for an exact value instead.
- **Wrong methods**:
  - each `wrong/` answer fails for its named reason on every variant;
  - the common mistakes for this skill are covered. Name any missing one; it is a finding.
  - one stands right at the pass mark, on the side that fails, and one breaks each rule of the input;
  - a test at the very edge of what the page promises is a literal, never computed;
  - lazy methods fail too, on every variant: try by script a value copied from the givens, 0, 1, one half, the largest entry;
  - `variants.py` rejects variants where a wrong method passes, without importing `ref.py` or `wrong/`.
- **Truth**:
  - statement and labels match `ref.py`;
  - figures match the numbers on the variants you checked, and a picture in space is seen from the side the page says (check with `draw.View(turn, tilt).page(…)`);
  - captions, and sentences with a count or a comparison, are true on every variant (by a script);
  - the facts and the claims about the field in the text are correct: look them up, do not judge them from memory.
- **Readability**: no label on another, nothing cut off, small variants readable.
- **Voice**: plain, friendly, precise where it must be; no idioms, since the learner reads English as a second language. Quote stiff or confusing places with a rewrite.
- **Time**: somebody who has the skill is fast (the owner, 2026-12-26). Say for each checkpoint how many minutes they need and on what; typing, sums by hand, waiting or repeating that take most of it are a finding. The time limit of code was tried on the Pi: the orchestrator tells you the numbers.
- **Fit**: the rating against the nearest problems and the block's order; the skills are right; the gist is one true line; it trains something the nearest problems do not.
- **Code**:
  - `figures.py` uses `draw.py`'s helpers (read its docstring). A private copy of one is a finding.
  - Neither `figures.py` nor `variants.py` imports `ref.py` or `wrong/`.

### Report
Blocking, then Should fix, then Nits. Give each finding a file and line, or a variant and page, and a concrete fix. End with the 2–3 screenshot paths that best show the result.
