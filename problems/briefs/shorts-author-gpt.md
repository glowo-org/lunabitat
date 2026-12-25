You work on the GitHub repository glowo-org/lunabitat, a practice judge for computer vision. Write 32 short questions: 8 for each of the skills `boundary-handling`, `grouped-reductions`, `histograms-and-tone-curves` and `intersection-over-union`.

A short question takes 10 to 30 seconds. It keeps a skill alive that the learner already got by solving a whole problem. It does not teach.

## Before you write

Start from the branch `main`. Read, in this order:

1. `shorts/README.md`: what makes a good question. These are the rules you are judged by.
2. The docstring at the top of `judge/shorts.py`: the file format, field by field.
3. These examples: `shorts/integral-images/rectangle-sum.py` (number), `shorts/non-maximum-suppression/who-survives.py` (choice with slips worked out per version), `shorts/integral-images/find-the-bug.py` (line of code), `shorts/non-maximum-suppression/what-changes-the-result.py` (multi), `shorts/plane-transformations/turn-about-a-point.py` (order).
4. The problems where the learner met the four skills, whose definitions and conventions your questions must follow exactly. The files in their `wrong/` folders are typical mistakes, good material for wrong options.
   - `boundary-handling`: `problems/conv2d-same/problem.md`, `problems/box-filter/problem.md`, `problems/median-filter/problem.md`, `problems/gaussian-blur/problem.md`, `problems/binary-opening/problem.md`. Each treats the border in its own way, so a question always says which way it means.
   - `grouped-reductions`: `problems/color-histogram/problem.md`, `problems/confusion-matrix/problem.md`, `problems/component-boxes/problem.md`.
   - `histograms-and-tone-curves`: `problems/color-histogram/problem.md`, `problems/otsu-threshold/problem.md`.
   - `intersection-over-union`: `problems/box-iou/problem.md`, `problems/nms/problem.md`. This skill is the IoU of two boxes; the IoU of masks and classes belongs to `segmentation-metrics`.
5. The questions that already touch these skills, so that you do not ask the same thing again: `shorts/median-and-bilateral-filters/corner-with-padding.py`, `shorts/otsu-threshold/class-zero-from-bins.py`, `shorts/non-maximum-suppression/when-it-goes.py`, `shorts/segmentation-metrics/iou-from-sizes.py`, `shorts/segmentation-metrics/iou-code-slip.py`.

For the mixed questions, with `ALSO`, use neighbouring skills the learner also has: `median-and-bilateral-filters`, `gaussian-blur`, `morphological-operations` or `convolution-2d` with `boundary-handling`; `confusion-matrix` or `region-properties` with `grouped-reductions`; `otsu-threshold` with `histograms-and-tone-curves`; `non-maximum-suppression` or `broadcasting` with `intersection-over-union`.

## What to write

- `shorts/boundary-handling/<name>.py`, `shorts/grouped-reductions/<name>.py`, `shorts/histograms-and-tone-curves/<name>.py` and `shorts/intersection-over-union/<name>.py`, eight files each, one question per file. Touch nothing else in the repository.
- Per skill: at least three kinds, at most four `choice`, at least five with `make` and `check`, one or two mixed questions with `ALSO`.
- `COMPOSER = "GPT-6.2 Sol"`. No `REVIEWER` line: somebody else checks your questions. No `HINTS` and no `_summary.py` either: other agents write those from your finished questions.
- No figures: a sentence that names the thing, where it is and how large it is does the work. If a question would be much better with one, write it without and name it in your last message.
- Only what the problems above teach. A question on something none of them mentions is thrown away, however good it is.
- Every text in English and in Vietnamese. The learner is Vietnamese and reads English as a second language: short plain sentences. The Vietnamese must read naturally, not word for word. Use the terms of the Vietnamese already in `shorts/` ("điểm ảnh", "mức xám", "khoảng (bin)", "biểu đồ tần suất (histogram)", "phần đệm", "cửa sổ", "hộp", "phần giao", "phần hợp").
- Numbers a person can handle in the head. If a fraction is the natural answer, choose numbers that give a short decimal such as 0.25, 0.4 or 0.75.
- The key is computed in `make`, never typed by hand. `check(p)` must reach it another way, for example by building small arrays and using the definition with numpy.
- Each wrong option is a mistake somebody really makes, and its slip names that mistake in one sentence. The slip and `WHY` must be true for every version `make` can draw.

Ideas to choose from or replace:

- `boundary-handling`: which value stands just outside a short row with zero, replicate or reflect padding; reflect with and without repeating the edge pixel, and the numpy `mode` of each; how many pixels of a window lie inside the image at a corner or along a side; which borders leave an image of one constant value unchanged under a mean filter, and how dark the corner gets with zero padding; how much padding keeps the size for a `k × k` kernel.
- `grouped-reductions`: what `a[idx] += 1` gives when an index repeats, against `np.add.at`; the output of `np.bincount` on a short array; the row and column behind one bin of `i * n + j`; what goes wrong without `minlength`; what the array must hold before `np.minimum.at` and `np.maximum.at`; which `ufunc.at` or `bincount` call does a given job.
- `histograms-and-tone-curves`: the bin of a value by `v * bins // 256`; how many values a bin holds when `bins` does not divide 256, and why a fixed bin width fails; what all the bins of a channel add up to; what shuffling the pixels changes; two different images with one histogram; which bins fill when an image gets brighter.
- `intersection-over-union`: two boxes from their corners; a box inside another; two equal boxes, one shifted by part of its width; boxes apart on both axes, where two negative sides multiply to a positive area; forgetting to take the intersection off the union; what moving or enlarging both boxes together does; what an IoU of 0 does not tell.

## Check your work

```bash
uv sync
uv run judge/judge.py verify-shorts boundary-handling grouped-reductions histograms-and-tone-curves intersection-over-union
```

It must end with `32 questions, 36 errors`, and those 36 are only the two kinds that wait for the other agents: `HINTS holds one to three hints` once per question, and `no _summary.py, which See why opens` once per skill. Any other error is yours to fix. If you cannot run it, say so. Then answer each question yourself from its text alone, without looking at the key. If you hesitate, the wording is not clear enough: rewrite it.

Work one skill at a time: write its eight questions, check them, commit them, then start the next skill. Four commits, one per skill.

## Hand in

Commit to a new branch `gpt/shorts-borders-counting-iou` and push it. Do not open a pull request and do not change `main`. In your last message list the thirty-two files, say whether the check ran and what it printed, and name any question you are not sure about.
