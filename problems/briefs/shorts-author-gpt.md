You work on the GitHub repository glowo-org/lunabitat, a practice judge for computer vision. Write 38 short questions: 8 for each of the skills `broadcasting`, `sliding-windows`, `fancy-indexing` and `dtype-care`, and 6 for `shifted-slices`.

A short question takes 10 to 30 seconds. It keeps a skill alive that the learner already got by solving a whole problem. It does not teach.

## Before you write

Start from the branch `main`. Read, in this order:

1. `shorts/README.md`: what makes a good question. These are the rules you are judged by.
2. The docstring at the top of `judge/shorts.py`: the file format, field by field.
3. These examples: `shorts/integral-image/rectangle-sum.py` (number), `shorts/nms/who-survives.py` (choice with slips worked out per version), `shorts/integral-image/find-the-bug.py` (line of code), `shorts/nms/what-changes-the-result.py` (multi), `shorts/transforms-2d/turn-about-a-point.py` (order).
4. The problems where the learner met the five skills, whose definitions and conventions your questions must follow exactly. The files in their `wrong/` folders are typical mistakes, good material for wrong options.
   - `broadcasting` (pairwise and batched operations instead of Python loops): `problems/box-iou/problem.md`.
   - `sliding-windows` (every window of an image, reduced to one number): `problems/max-pool/problem.md`, `problems/median-filter/problem.md`. Both pages stack shifted or strided slices; neither names `sliding_window_view`, so a question that uses it says what it returns.
   - `fancy-indexing` (gathering many values at once with index arrays): `problems/rectangle-sums/problem.md`, and the row and column index arrays of `problems/nearest-resize/problem.md`.
   - `dtype-care` (integer overflow, exact integer rounding, keeping the input dtype): `problems/rgb-to-gray/problem.md`, `problems/nearest-resize/problem.md`.
   - `shifted-slices` (a window operation as a sum of shifted slices of the whole image): `problems/conv2d-same/problem.md`.
5. The questions that already touch these skills, so that you do not ask the same thing again: `shorts/iou/one-pair-in-the-matrix.py`, `shorts/integral-image/big-enough.py`, `shorts/integral-image/what-it-costs.py`, `shorts/histogram/multiply-before-casting.py`, `shorts/rank-filter/median-of-nine.py`, `shorts/nearest-interpolation/which-pixel.py`.

   Another author writes `pooling`, `luma`, `confusion-matrix`, `region-stats` and `vector-branches` at the same time, partly from the same problems. How many windows fit and how large the output is belongs to you (`sliding-windows`), and so do overflow and rounding (`dtype-care`); what pooling keeps or loses, and what the grey weights mean, belongs to them.

For the mixed questions, with `ALSO`, use neighbouring skills the learner also has: `iou` with `broadcasting`; `rank-filter` with `sliding-windows`; `integral-image` or `nearest-interpolation` with `fancy-indexing`; `histogram` or `integral-image` with `dtype-care`; `cross-correlation` or `border-handling` with `shifted-slices`.

## What to write

- `shorts/<skill>/<name>.py`, one question per file, as many for each skill as said above. Touch nothing else in the repository.
- Per skill: at least three kinds, at most half of them `choice`, all but one with `make` and `check`, one or two mixed questions with `ALSO`. No two that ask the same thing in other words: if a skill runs out of things worth asking, write fewer and say so.
- `COMPOSER = "GPT-6.2 Sol"`. No `REVIEWER` line: somebody else checks your questions. No `HINTS` and no `_summary.py` either: other agents write those from your finished questions.
- No figures: a sentence that names the thing, where it is and how large it is does the work. If a question would be much better with one, write it without and name it in your last message.
- Only what the problems above teach. A question on something none of them mentions is thrown away, however good it is.
- Every text in English and in Vietnamese. The learner is Vietnamese and reads English as a second language: short plain sentences. The Vietnamese must read naturally, not word for word. Use the terms of the Vietnamese already in `shorts/` ("điểm ảnh", "mảng", "trục", "hàng", "cột", "cửa sổ", "lát cắt", "chỉ số", "kiểu số", "tràn số").
- Four things went wrong most often in the last batches, so check each of your questions for them:
  - **An answer that never changes.** Over the versions of `make` the key must vary: not always the first number plus 1, not the same two options every time, not a wrong line that always stands in the same place or is the only one of its kind.
  - **A `number` question without `SLIPS`.** Every one names its one or two likely wrong numbers, each with the mistake that leads there.
  - **A word the learner may never have met.** They solved the problems listed above and perhaps no other. What a solution of them needs (such as `None` in an index, or `np.bincount`) counts as known; any other concept, function or term those pages do not explain is left out, or explained in half a sentence where it stands. If the key rests on a convention, the question says it.
  - **A reason that reads two ways.** `WHY` shows the numbers of its version ("51 · 5 = 255 is below 256, 52 · 5 = 260 is not") rather than a rule in words.
- Numbers a person can handle in the head. If a fraction is the natural answer, choose numbers that give a short decimal such as 0.25, 0.4 or 0.75.
- The key is computed in `make`, never typed by hand. `check(p)` must reach it another way, for example by building small arrays and using the definition with numpy.
- Each wrong option is a mistake somebody really makes, and its slip names that mistake in one sentence. The slip and `WHY` must be true for every version `make` can draw.

Ideas to choose from or replace:

- `broadcasting`: the shape that comes out of two shapes, and which pairs of shapes do not fit; where a `None` has to go so that every row of one array meets every row of the other; what the entry `[i, j]` then compares; an axis of length 1 that is repeated; the shape of a pairwise result before and after a sum or a maximum over the last axis; how many numbers a pairwise array holds; `(H, W, 3)` times `(3,)` against `(H, W)` times `(3,)`.
- `sliding-windows`: how many windows fit along a side, with a stride, and what happens to a last row that does not fill one; the shape of the output; over which axis the maximum or the median of the stacked slices is taken; how many slices a `k × k` window needs, against how many windows there are; the slice of an image that holds the values at one offset of every window.
- `fancy-indexing`: what `a[[2, 0, 2]]` gives; `image[rows, cols]` (pairs) against `image[rows][:, cols]` (a grid), and the two shapes; one read of a table per query, all at once; an index array that repeats or leaves out an entry.
- `dtype-care`: what `np.uint8(200) + np.uint8(100)` leaves in a `uint8` array; which line has to convert, before or after the multiplication; rounding half up with `(x + 500) // 1000`; why `//` on integers is exact where a float may fall just below a whole number; the difference of two `uint8` images; the smallest type that holds a given sum; a result that must keep the dtype of its input.
- `shifted-slices`: which two slices of an image line up for a shift by `dx`; how many whole-image additions a `k × k` kernel needs, against the operations per pixel; which pixels of the output a slice adds nothing to; one kernel entry as one shifted copy; the direction of the shift for the entry right of the centre.

## Check your work

```bash
uv sync
uv run judge/judge.py verify-shorts broadcasting sliding-windows fancy-indexing dtype-care shifted-slices
```

It must end with `38 questions, 42 errors`, and those 42 are only the two kinds that wait for the other agents: `HINTS holds one to three hints` once per question, and `no _summary.py, which See why opens` once per skill except `broadcasting`. Any other error is yours to fix. If you cannot run it, say so. Then answer each question yourself from its text alone, without looking at the key. If you hesitate, the wording is not clear enough: rewrite it.

Work one skill at a time: write its questions, check them, commit them, then start the next skill. Five commits, one per skill.

## Hand in

Commit to a new branch `gpt/shorts-numpy-craft` and push it. Do not open a pull request and do not change `main`. In your last message list the thirty-eight files, say whether the check ran and what it printed, and name any question you are not sure about.
