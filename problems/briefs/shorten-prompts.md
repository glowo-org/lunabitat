# The prompts of a shortening, as sent for the pilot (`contrast-stretch`, `convex-hull` and six concepts)

Each batch gets these, in this form; only what is said about the problems and concepts themselves changes.

## To the agent that writes concepts (phase 1)

Read `{scratchpad}/brief.md` first: it is your brief. You write the **concepts** of the pilot; two other agents rewrite the statements at the same time and link yours. Do **phase 1** for these six, each a new file `concepts/<id>.py` (these are the first files of the bank, so they set its standard). Edit only those files.

1. `min-max-stretch`: the linear map that sends the smallest value to 0 and the largest to 1; its weakness for a single extreme value. The wider subject is contrast stretching, which has no concept yet: name it without a link. Do not present the percentile stretch as the cure: a problem teaches that.
2. `percentile`: what the p-th percentile of a list is, how it is read between two values (linear interpolation, numpy's default; other rules exist), that a few extreme values hardly move it. `between_positions` in `problems/contrast-stretch/figures.py` is a reviewed figure of the interpolation you may bring over and adapt; the page drops it.
3. `clip`: keep a value inside an interval; `np.clip`.
4. `turn-direction`: walking from a to b to c, is it a left turn, a right turn, or straight on: the sign of the 2D cross product, and that the sign flips between y up (textbooks) and y down (images), as do clockwise and counter-clockwise. Written so that any problem that needs clockwise or counter-clockwise, or the side of a line a point is on, can link it. `turns` in `problems/convex-hull/figures.py` is a reviewed figure you may bring over and adapt.
5. `gift-wrapping`: the idea, the steps in words, the cost O(N K).
6. `monotone-chain`: Andrew's algorithm: the sort, the two sweeps with a stack, the turn test that pops, the cost. `one_step` in `problems/convex-hull/figures.py` is a reviewed figure you may bring over and adapt. It may link `turn-direction`.

`gift-wrapping` and `monotone-chain` find a convex hull; the problem `convex-hull` opens them only after its solution is accepted, but write them as ordinary concepts. Say in a few words what a convex hull is where they need it (there is no concept for it).

Each file sets `TITLE`, `TEXT`, `COMPOSER = "Opus 5.6"` and, where it has one, `figures(p, lang)`. In phase 1 the `"vi"` texts must exist for the checks: copy the English there with a comment `# phase 2`. Look at every concept at the panel's width with the helper of the brief before you report.

## To the agent that shortens a statement (phase 1): `convex-hull`

Read `{scratchpad}/brief.md` first: it is your brief. Do **phase 1** on **`problems/convex-hull/`** ("Convex Hull of a Shape", 1300, tier 1), a one-page code problem without variants. Edit only `problem.md` and `figures.py` there (`problem.vi.md` in phase 2).

What the owner said of it: "The lesson is how to find the convex hull of a shape." How to tell the direction of a turn "is still a prerequisite: it only needs to be mentioned, it does not need to be in the statement. The same for gift wrapping and Andrew's monotone chain: they are not necessarily prerequisites, but related enough to be mentioned in the note or the references." The current version "spends too much of its length on explaining every small notion".

Concepts another agent is writing right now, for you to link: `turn-direction` (left, right or straight on from the sign of the 2D cross product, y up and y down), and `gift-wrapping` and `monotone-chain`, which give the solution away, so they go into `after_ac` (until their files are there, verify says they do not exist; that is expected). The words that carry the link to `turn-direction` can be "counter-clockwise".

Here `main` itself explains prerequisites (the inequality of the turn, the steps of the monotone chain in its Note), so come out clearly below its 630 words. The order of the vertices must stay beyond doubt in words alone: the start, counter-clockwise as seen on the screen with y down, collinear points left out, the two cases without a polygon. In the Note keep what is about this problem and saves the learner a wrong turn (exact integers, only the ends of each row matter, the speed of numpy scalars in a loop), each in a sentence or two, as long as it does not give the algorithm away.

Figures: one of the lesson (a shape with its hull, the vertices numbered in the order to return them is the most useful one, perhaps on the mask of the Example so that one figure does both), a second only if it earns its place. Remove from `figures.py` what the page no longer shows, once the concepts' agent has had time to copy `turns` and `one_step` (they are in git at HEAD in any case).

`problem.vi.md` still belongs to the old page until phase 2, so verify complains about it (figures it names, links it lacks): expected in phase 1, and nothing else may fail.

## To the agent that shortens a statement (phase 1): `contrast-stretch`

Read `{scratchpad}/brief.md` first: it is your brief. Do **phase 1** on **`problems/contrast-stretch/`** ("Percentile Contrast Stretch", 900, tier 1), a one-page code problem without variants. Edit only `problem.md` and `figures.py` there (`problem.vi.md` in phase 2).

What the owner said of it: "The lesson is how the percentile stretch works and why it gets rid of the hot pixel." The version on `main` "is precise, and enough to understand, as long as the learner knows the prerequisites: the min–max stretch, percentiles and clip"; the current one "spends too much on those prerequisites instead of the point of the problem".

Concepts another agent is writing right now, for you to link: `min-max-stretch`, `percentile`, `clip` (until their files are there, verify says they do not exist; that is expected). What a hot pixel is fits in half a sentence. "Percentiles use numpy's default (linear interpolation)" is a convention and stays on the page.

The figure of the lesson: the photo, its min–max stretch and its percentile stretch side by side (`hot_pixel` in the current `figures.py`). A second one only if it shows, at a glance, why the percentiles stay where they are while the maximum jumps, and the text cannot say it as fast. Remove from `figures.py` what the page no longer shows, once the concepts' agent has had time to copy `between_positions` (it is in git at HEAD in any case).

`problem.vi.md` still belongs to the old page until phase 2, so verify complains about it (figures it names, links it lacks): expected in phase 1, and nothing else may fail.

## To the reviewer (one, for the statements and concepts of a batch together)

Read `{scratchpad}/review.md` first: it is your brief. Review the pilot: `problems/contrast-stretch/` (`problem.md`, `figures.py`), `problems/convex-hull/` (`problem.md`, `figures.py`), and `concepts/clip.py`, `gift-wrapping.py`, `min-max-stretch.py`, `monotone-chain.py`, `percentile.py`, `turn-direction.py` (their `"vi"` texts are still copies of the English, on purpose).

Points their writers left open for you:
- `contrast-stretch` is at 1.495 times `main`, right at the limit of 1.5: can anything go? It has one figure; a second one (the histogram with the ranges min to max and lo to hi, which shows that the maximum jumps and the percentiles stay) was left out as no faster than the two sentences under the formula. Is that right? Those two sentences are the heart of the lesson: are they true, and as clear as they can be?
- `convex-hull` rewords the direction ("from the start to the right along the bottom of the shape (straight down first if the left side is a vertical edge), then back along the top") because `main`'s "down and to the right" does not hold for every shape. Check it against odd shapes: a flat bottom, a start at the lowest row, a vertical left side, a slanted segment, a vertical segment.
- `min-max-stretch` says that equal values need a rule of their own; `turn-direction` uses "left" as seen by the viewer, and says how the sign flips with y. Check the signs by hand and with numbers.

Edit nothing.

## To the agent that wrote the concepts, with the review (phase 2)

The review of the six concepts is in, nothing blocking: the signs, the numbers and both algorithms were checked by running them. Do phase 2 of your brief now: these fixes, then Vietnamese. (Tables have borders in a concept now, and verify says so when a caption with `]` keeps a line from reading as a figure.)

Fixes
1. `turn-direction`: a page links "counter-clockwise" about going round a polygon, but the text speaks of one turn only. Add at the end: "Going counter-clockwise round a convex polygon, every turn is a left turn." To make room, cut "With $y$ up, the same turn gives $+8$."
2. `clip`, last paragraph: not true everywhere (OpenCV stops at 255, and `np.uint8(260)` raises an error in the installed numpy) → "On images, clip before you convert to 8 bits. In numpy, `astype(np.uint8)` does not stop at 255, it starts again from 0: an integer 260 becomes 4."
3. `clip`, caption: → "Three values clipped to the interval from 0 to 1 (green)."
4. `percentile`, caption: the formula breaks across lines → "The 90th percentile of 2, 4, 7, 8, 12 is at position $3.6$, so it is $8 + 0.6 \cdot (12 - 8) = 10.4$."
5. `gift-wrapping`, step 1: → "Start at the leftmost point, or the lowest one if several are leftmost. It is always a corner."
6. `monotone-chain`, step 2: say when to stop looking: "drop $b$ and look again, while two are left."
`min-max-stretch` stands. Set `REVIEWER = "Opus 5.6"` in all six.

Vietnamese: the `"vi"` texts and titles, and the words inside figures. Terms, the same ones the two statements use now; the owner writes them this way himself:
- min–max stretch, clip: keep the English words (title "Min–max stretch", "Clip"); say in plain Vietnamese what each does. Contrast stretching → "kéo giãn độ tương phản (contrast stretching)".
- percentile → "phân vị", at first use "phân vị (percentile)"; median → "trung vị"; linear interpolation → "nội suy tuyến tính".
- turn direction → title "Hướng rẽ"; left / right turn → "rẽ trái / rẽ phải"; (counter-)clockwise → "(ngược) chiều kim đồng hồ"; cross product → "tích có hướng (cross product)".
- convex hull → "bao lồi (convex hull)"; gift wrapping → "Thuật toán bọc quà (gift wrapping)"; monotone chain → "Thuật toán chuỗi đơn điệu của Andrew (monotone chain)"; stack → "ngăn xếp (stack)"; corner of a hull → "đỉnh".
- pixel → "điểm ảnh".

`uv run judge/judge.py verify-concepts` must pass. Look at each concept in both languages at the panel's width. Report as the brief says.

## To the agent that shortened a statement, with the review (phase 2): `contrast-stretch`

The review of contrast-stretch is in, nothing blocking. Do phase 2 of your brief now: these fixes, then Vietnamese.

Fixes
1. `problem.md`, the two sentences under the formula → "What matters is how many pixels are hot, not how bright they are. While fewer than about $p$ percent are, $\mathrm{hi}$ stays among the normal values, and the hot ones are clipped to 1." (The first sentence was loose: a percentile does return a brightness, and the condition came only after it.)
2. `figures.py`, `_photo`: in the third picture the white sky of the top row merges with the white page, so the photo looks notched. Draw a thin gray frame around all three pictures.
3. The caption, two sentences: "Red frame: the hot pixel. It leaves the min–max stretch almost black; the percentile stretch ($p = 2$) clips it, and the house is clear."
The rest stands: no second figure, the gloss on the hot pixel stays, no note on choosing $p$.

Vietnamese (`problem.vi.md`, written new from the new English page, not patched from the old translation). Terms, the same ones the concepts' agent uses now; the owner writes them this way himself:
- min–max stretch, percentile stretch, hot pixel, clip: keep the English words, as the owner does ("phần nằm ngoài thì clip về 0 hoặc 1"; do not coin "kéo giãn", "pixel nóng").
- percentile → "phân vị", at its first use "phân vị (percentile)".
- pixel → "điểm ảnh" (but "hot pixel" stays).
- linear interpolation → "nội suy tuyến tính".
The voice of a good opening, from what the owner liked: "Min–max stretch kéo dải đó ra cả khoảng [0, 1], nhưng chỉ một hot pixel là đủ làm hỏng". Words inside the figure follow (`name(p, lang)`), and unused words go.

After this `uv run judge/judge.py verify contrast-stretch` must pass with no complaint at all. Look at the page in both languages. Report as the brief says.

## To the agent that shortened a statement, with the review (phase 2): `convex-hull`

The review of convex-hull is in, nothing blocking; your new wording of the direction was checked against every 4×4 mask and is right where `main` was not. Do phase 2 of your brief now: these fixes, then Vietnamese.

Fixes
1. The paragraph after the Example repeats the figure and its caption → "The picture above shows this mask; the list goes through its vertices 1 to 5."
2. Note, first bullet: "Decide every turn with an integer" does not say which one → "Decide every turn with the integer cross product, and compare it with exactly zero."
3. Bring back one bullet of `main`'s Note, short: "OpenCV calls this order `clockwise=True`: its documentation assumes $y$ points up."
4. Start rule: "the one with the smaller $y$, the higher on the screen" → "the one with the smaller $y$ (higher on the screen)".
The solidity paragraph stays: it is why the problem matters, and it explains the sample pictures.

Vietnamese (`problem.vi.md`, written new from the new English page, not patched from the old translation). Terms, the same ones the concepts' agent uses now:
- convex hull → "bao lồi", at first use "bao lồi (convex hull)"; vertex → "đỉnh"; edge → "cạnh"; pixel → "điểm ảnh"; foreground pixel → "điểm ảnh của hình" or "điểm ảnh tiền cảnh (foreground)", one of them throughout.
- counter-clockwise → "ngược chiều kim đồng hồ" (these words carry the link).
- gift wrapping → "thuật toán bọc quà (gift wrapping)"; Andrew's monotone chain → "thuật toán chuỗi đơn điệu của Andrew (monotone chain)". The owner uses both names.
- cross product → "tích có hướng (cross product)".

After this `uv run judge/judge.py verify convex-hull` must pass with no complaint at all. Look at the page in both languages. Report as the brief says.
