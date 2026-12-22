# The prompts of a revision, as sent for `lu-partial-pivoting` (PR 42)

Each problem gets these three, in this form; only what is said about the problem itself changes.

## To the agent that revises (phase 1)

Read `{scratchpad}/brief-rollout.md` first: it is your brief. Do **phase 1** on **`problems/lu-partial-pivoting/`** ("Rows That Swap Places", 1400, block `linear-systems`), a one-page **code** problem without variants (like `warp-affine`: every figure function gets `p = None`; check with `uv run judge/judge.py page lu-partial-pivoting` and `node web/scripts/proof-sheet.mjs lu-partial-pivoting --out <dir>`). `solve(A)` returns perm, L and U stacked; the statement explains why rows must move (a zero pivot, a tiny pivot that blows up the multipliers in float64), the rule (bring up the largest |entry| in the column), and the output format. Keep `## Task` with the `def solve(...)` line on one line, every constraint, `## Example`, `## Note`, and the exact output convention; `gen.py`, `ref.py`, `check.py`, `wrong/` stay as they are, and `uv run judge/judge.py verify lu-partial-pivoting` must pass. Pictures that help: a matrix as a grid of cells where the pivot column is searched and two rows swap places (arrows), the 2×2 example with 1e-20 showing the multiplier blowing up, L and U as triangles, perm as where each row went. Figures explain the method; they must not hand over a complete solution in code. `draw.py` has helpers (see its docstring); `problems/rows-and-transposes/figures.py` and `problems/eliminate-by-hand/figures.py` (being revised now) draw matrices as grids of cells, which you may borrow from.

## To the reviewer

Read `{scratchpad}/brief-rollout-review.md` first: it is your brief. Review **`problems/lu-partial-pivoting/`** ("Rows That Swap Places", 1400, block `linear-systems`), a one-page **code** problem without variants, revised under D-020 by an Opus reviser who has finished phase 1: `problem.md` rewritten (the original is at `{scratchpad}/lu-partial-pivoting/problem.orig.md`) and a new `figures.py` with 5 figures (`tiny_pivot`, `pivot_search`, `output_layout`, `example_steps`, `block_update`). Read the page with `uv run judge/judge.py page lu-partial-pivoting` and its proof sheet (`node web/scripts/proof-sheet.mjs lu-partial-pivoting --out <dir>`). Since it is a code problem, check hardest that: every constraint, the `def solve(...)` line (on one line), the exact output convention (perm, L, U stacked, `A[perm] = L U`), `## Task`, `## Example`, `## Note` and the judging rules are kept and unchanged in meaning against the original; the figures explain the method without handing over a complete solution; the Example's numbers and figure agree; `gen.py`, `ref.py`, `check.py`, `wrong/` are untouched and verify passes. The reviser drew matrices with a private `_grid`, `_cell`, `_canvas`: `draw.py` now has `Plane.matrix` / `matrix()` / `canvas()` (stacked fractions, `strong`, `dim`, `outline`, `names`, `label`; see its docstring): name what should move to them. If the proof-sheet PNG is exactly 2008 px tall, re-run it with `--height`. Report in the brief's format: blocking, should fix, nits, voice, then the screenshots that show them.

## To the agent that revised, with the review (phase 2)

The Opus review of lu-partial-pivoting is in. Do **phase 2** of your brief now: the fixes below first, then the Vietnamese translation.

What already passes:
- Verify passes: ref AC, the TLE file TLE, all 7 WA files WA.
- `gen.py`, `ref.py`, `check.py`, `visual.py` and `wrong/` are untouched.
- The frontmatter, `## Task`, the one-line `def solve(...)` and both code blocks are byte-identical to the original.
- The output convention is kept, and all six Note bullets are there.
- Every figure checks out by hand, and there is no answer leak.
- The text is plainer and precise where it matters.

Before you start:
- Read the "Phase 2" part of `{scratchpad}/brief-rollout.md` again.
- Screenshots are in `{scratchpad}/review-lu-partial-pivoting/`.

**Blocking**: none.

**Should fix**
1. **Private copies → `draw.py`**, so this problem looks like eliminate-by-hand (which is moving to `matrix()` too):
   - `_canvas` → `canvas(width, height)`.
   - `_grid` + `_cell` → `f.matrix(M, at=(x, y), cell=(cw, ch), fills=…, strong=…, colors=…, dim=…)`. The callers ignore the return value.
   - Keep `PALE` as the band's fill, but `matrix` shades fills at 0.16 (or `shade=`), so check that the band still reads.
   - Drop `_text` and the `Fraction` import: `Plane.matrix` writes floats with `%g` and strings as LaTeX lite.
   - `block_update` (L286–303) → `f.matrix([[""] * n for _ in range(n)], at=…, cell=c, fills={…}, strong={(k, k)}, outline=((k + 1, k + 1), (n - 1, n - 1)), brackets=False)`.
   - Keep `_tags` and `_swap`: `draw.py` has nothing like them.
2. **Idioms:**
   - L45 → "No row is multiplied by a large number before it is subtracted, and that keeps the rounding errors small."
   - L29 caption → "the multiplier $10^{20}$ (red) makes the 1 disappear".

**Nits**
- L39 caption → "so rows 2 and 4 change places".
- `WORDS` keys `after_swap` and `is_a` are unused: use them or drop them before translating.
- `example_steps`, middle panel: the finished pivot −4 is gray there but blue in the last panel. Pick one; gray for "finished" is fine if consistent.
- L119 → "and $L$, which keeps the multipliers unchanged".
- L19 → "This happens with ordinary data."
- L13: optionally restore "with `DECOMP_LU`" after `cv2.solve`.

Then translate:
- Add `problem.vi.md` (AUTHORING §2 **Translations**). The title stays English.
- Keep the `## Task` signature line, the code blocks and the output convention exactly as in English. Translate only the prose around them.
- Report.
