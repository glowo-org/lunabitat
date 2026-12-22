## Reviewing a new linear-algebra problem (blocks 4–5, M-007)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`. A Fable composer has just written ONE new problem in `problems/<slug>/`: pages in the tutor voice, answer checkpoints with variants (or code), `ref.py`, `wrong/`, `figures.py`. Edit nothing. Report your findings; the composer applies them and then translates the problem into Vietnamese.

### What the problem was meant to be
The owner picked it from the ideas in `{scratchpad}/ideas-blocks-4-5.md`; read its section. Where the composer departed from that section, judge whether the change is right. The composer's report explains what it changed, and I will paste it to you.

### Your checklist
- `problems/AUTHORING.md` §3, all of it: duplicate, answer leaks, statement against code, tests, figures and voice, fit.
- §2's rules for answer checkpoints and variants, **Voice**, **Figures** and **Multi-step texts** (the overview is an opening only: no list or count of checkpoints).
- The models, already reviewed: `problems/columns-of-a-matrix/`, `problems/count-the-solutions/`, `problems/area-scale-and-inverse/`, and `problems/lu-partial-pivoting/` for code.

### How to look
- `uv run judge/judge.py verify <slug>` must pass.
- `uv run judge/judge.py page <slug> --variant N` prints the pages.
- The dev server runs at http://localhost:5173; do not start or stop it. `node web/scripts/proof-sheet.mjs <slug> --v N --out {scratchpad}/review-<slug>` writes a PNG per page; read them. If a PNG is exactly 2008 px tall, run it again with `--height`.
- Look at **at least 6 variants**, chosen for the worst cases: every mode, the smallest and largest numbers, nearly dependent vectors.
- Work at least two variants **by hand**, end to end, as the learner would: is the hand work feasible? Are the numbers exact? Does the page say enough to get there?

### Judge
- **Answer leaks**:
  - no brief figure or field label draws, labels or lets the learner read off an asked value (from a grid, for instance);
  - fixed example numbers are no variant's values;
  - a field with few possible values can be guessed: ask for an exact value instead.
- **Wrong methods**:
  - each `wrong/` answer fails for its named reason on every variant;
  - the common mistakes for this skill are covered. Name any missing one; it is a finding.
  - `variants.py` rejects variants where a wrong method passes, without importing `ref.py` or `wrong/`.
- **Truth**:
  - statement and labels match `ref.py`;
  - figures match the numbers on the variants you checked;
  - captions are true on every variant;
  - the facts and CV claims in the text are correct.
- **Readability**: no label on another, nothing cut off, small variants readable.
- **Voice**: plain, friendly, precise where it must be; no idioms, since the learner reads English as a second language. Quote stiff or confusing places with a rewrite.
- **Fit**: the rating against the nearest problems and the block's order; the skills are right; the gist is one true line; it trains something the nearest problems do not.
- **Code**:
  - `figures.py` uses `draw.py`'s helpers (read its docstring). A private copy of one is a finding.
  - Neither `figures.py` nor `variants.py` imports `ref.py` or `wrong/`.

### Report
Blocking, then Should fix, then Nits. Give each finding a file and line, or a variant and page, and a concrete fix. End with the 2–3 screenshot paths that best show the result.
