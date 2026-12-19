## Revising a linear-algebra problem: figures, a plainer voice, then Vietnamese (D-020, D-021)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`: a Codeforces-style practice judge for computer vision and the maths under it. You revise ONE problem in two phases. Do not commit. Work only in your problem's folder.

### Why
The owner (Vietnamese; English is their second language) found the linear-algebra pages text-only and dry. Three problems were redone in a new style and they liked it: figures drawn from each variant's numbers, a tutor's voice, and a Vietnamese translation they can switch to. You bring one more problem up to that standard.

### Read first
- `problems/AUTHORING.md` §2: **Voice**, **Figures**, **Translations**, **Multi-step texts** (the overview is an opening only: no list or count of checkpoints), and §3 **Figures and voice**. These rules include every lesson of the earlier reviews; follow them closely.
- The models, revised and reviewed: `problems/columns-of-a-matrix/` and `problems/build-a-transform/` (problems with variants and checkpoints), `problems/warp-affine/` (a one-page code problem without variants). Read their pages, `figures.py` and `*.vi.md`. Look at a few proof sheets of them to see the target.
- `judge/draw.py` (docstring and signatures: `Plane`, `Space`, `row`, `fit`, `tick_step`, `Plane.numbers/place/walk/lattice/grid_image/angle/turn_arrow/arc_segments`, `Widget`) and the judge docstring (`judge/judge.py`, top) for `figures.py`, `show(p, lang)` and `*.vi.md`.

### Tools
- The dev server runs at http://localhost:5173 (do not start or stop it). `node web/scripts/proof-sheet.mjs <slug> --v N [--lang vi] [--page K] --out <dir>` writes one PNG per page (overview, then each checkpoint's brief and after pages), as tall as the page. Read the PNGs. Use a directory under `{scratchpad}/<slug>/`.
- `uv run judge/judge.py page <slug> [--variant N] [--lang vi]` prints the pages; `uv run judge/judge.py verify <slug>` must pass (it draws every figure on every variant, checks the lock and the translations).

### Phase 1, now: English pages and figures
- Rewrite every page (`problem.md`, each `checkpoint.md`, each `after.md`) in the voice of §2: picture or situation first, the idea in plain words, then the formula, then a tiny example; talk to the learner; plain words, no idioms. Keep definitions, conventions, `## Task` (the `def solve(...)` line on one line) and `## What to submit` precise. About the same length, or shorter, apart from captions.
- Add `figures.py` with figures wherever something can be drawn: in every brief whose objects have a shape (givens only, never what a field asks for) and on the after pages (what the answer means). A widget (`linear-map`, `vectors`) where dragging teaches something, on after pages or in a practice problem's brief with other numbers; never in a gate's brief.
- Look at the worst variants (list the problem's awkward cases: nearly parallel vectors, tiny and large entries, every mode) on proof sheets, and fix what you see.
- Do not change `variants.py`, `variants.lock`, `ref.py`, `gen.py`, `check.py`, `wrong/`, `fields:` or what a field asks (labels may be reworded). Numbers the text needs go in `show(p)`, never in `variants.py`.
- Then report (below) and stop. A reviewer will look at your work.

### Phase 2, when you get the review: fixes, then Vietnamese
- Apply the review's findings.
- Then translate every page into Vietnamese as §2 **Translations** says (`problem.vi.md`, `checkpoint.vi.md`, `after.vi.md`; figure words via `name(p, lang)`, template words via `show(p, lang)`; English output unchanged: snapshot `page` output before you add `lang` to figures, compare after). Check `--lang vi` on several variants and every mode, and a few proof sheets with `--lang vi`.
- Report again.

### Report (brief, both phases)
What changed page by page; one before/after quote of the voice; the figures (where, what they show); the variants and pages you looked at; anything in `draw.py` that got in the way (say what would help; do not edit `judge/`); the paths of the 3–4 screenshots that best show the result. In phase 2, also: how you checked the English is unchanged, and 3–5 Vietnamese term choices you were unsure of.
