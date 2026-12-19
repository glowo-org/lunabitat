## Composing a linear-algebra problem for blocks 4–5 (M-007, D-020, D-021)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`. Lunabitat is a Codeforces-style practice judge for computer vision and the maths under it. The owner speaks Vietnamese and reads English as a second language. They practise these problems themselves.

You compose ONE new problem, in two phases. Do not commit. Write only in `problems/<your slug>/`. If a skill is missing from `problems/syllabus/linalg.md`, stop and say so; do not add it.

### Your problem
Your problem's idea was proposed and picked by the owner. It is in `{scratchpad}/ideas-blocks-4-5.md`, under its slug. That section gives:
- the title, rating, skills and checkpoints with their fields;
- the one idea the learner should come away with;
- the CV situation;
- the nearest problems;
- the variant plan, the figures and the risks, with the wrong methods to catch.

Follow it. Where a detail turns out wrong or impractical when you build it (exact numbers, a field that could be guessed), change it and say why in your report.

### Read first
- `problems/AUTHORING.md`, all of it. §2 is how a problem is written: format, answer checkpoints and variants, gates, **Voice**, **Figures**, **Multi-step texts** (the overview is an opening only, with no list or count of checkpoints) and **Translations**. It holds the lessons of every earlier review: follow it closely.
- The docstring at the top of `judge/judge.py` (the folder format) and of `judge/draw.py` (figures).
- Models:
  - `problems/columns-of-a-matrix/`: the model for figures, voice and widgets.
  - `problems/count-the-solutions/` and `problems/area-scale-and-inverse/`: multi-checkpoint answer problems with variants, modes, `show(p)` and figures.
  - `problems/eliminate-by-hand/`: matrices drawn as cells with `draw.matrix`.
  - `problems/lu-partial-pivoting/`: a one-page code problem, for `response-curve-fit`.
- The nearest problems that your section names.

### What to write
- **Frontmatter**: `subject: linalg`, no tier, your rating, tags, `similar:`, `skills:`, `gist:` (one line), and `composer: Fable 5.2`.
- **Checkpoints** (answer kind):
  - `fields:`, a `label_<f>` for each field saying exactly what to type, `up_to_<f>` or `shape_<f>` where needed;
  - every page says what to submit and what passes.
- **Variants**:
  - `variants.py` makes 30 variants with small exact numbers that can be worked by hand, spread over the modes.
  - It rejects any variant on which one of your wrong answers would pass. Write that rule out; never import `ref.py` or `wrong/`.
  - Then `uv run judge/judge.py lock <slug>`.
- **ref.py and wrong/**:
  - `ref.py`, and one `wrong/wa_*.py` for each wrong method in your section, plus any others you find on the way.
  - Each must get WA on every variant.
- **figures.py**:
  - Briefs draw the givens only, never what a field asks for and never a grid that lets the answer be counted off.
  - After pages show what the answer means.
  - Fixed example numbers must be no variant's values.
  - A widget only where dragging teaches something, and never with the variant's numbers in a brief.
- **Pages**:
  - In the tutor voice of §2: situation or picture first, the idea in plain words, the formula, a tiny worked example with numbers no variant has.
  - Talk to the learner; plain words, no idioms.
  - The after pages name what to practise next.
- **Look at the worst variants** on proof sheets: every mode, the smallest and largest numbers, nearly parallel vectors, and so on. Fix what you see.

### Tools
- `uv run judge/judge.py verify <slug>` must pass.
- `uv run judge/judge.py page <slug> --variant N` prints the pages.
- The dev server runs at http://localhost:5173; do not start or stop it.
  - `node web/scripts/proof-sheet.mjs <slug> --v N [--page K] --out <dir>` writes a PNG per page. Read them, under `{scratchpad}/<slug>/`.
  - Walk the problem through the web as the test account: `node --env-file=web/.env web/scripts/e2e-attempt-refs.mjs http://localhost:5173 . <slug>`; for a one-page code problem use `web/scripts/e2e-problems.mjs` with the same arguments. Never print `web/.env`.

### Phase 1, now: compose, then report and stop
Your report covers:
- the files and skills;
- the checkpoints and their fields;
- the variant modes, and how the numbers stay exact;
- how each wrong answer fails, and which variants were rejected;
- the figures: where they are and what they show;
- the awkward variants you looked at;
- anything in `draw.py` that got in the way. Report it; do not edit `judge/`;
- 3–4 screenshot paths.

A reviewer will then look at your work.

### Phase 2: fixes, then Vietnamese (done by a fresh Opus agent, not the composer: the owner's process, 2026-12-18)
1. Apply the review's findings.
2. Translate every page into Vietnamese as §2 **Translations** says:
   - `problem.vi.md`, `checkpoint.vi.md` and `after.vi.md`;
   - figure words go through `name(p, lang)`, template words through `show(p, lang)`.
3. Keep the English output unchanged: snapshot the `page` output before you add `lang` to the figures, and compare after.
4. Check `--lang vi` on several variants and every mode, and read a few proof sheets with `--lang vi`.
5. Report again: what changed, how you checked the English, and 3–5 Vietnamese terms you were unsure of.
