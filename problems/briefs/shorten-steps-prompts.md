# The prompts of a shortening with steps, as sent for the trial the owner approved (`split-along-a-line`, `rows-and-transposes`, `rotate-about-centre`, 2026-12-22)

Each batch gets these, in this form; only what is said about the problems themselves changes. The two rules on the opening came after them (W-023), and are in the briefs.

## To the agent that shortens a problem (phase 1): `rows-and-transposes`

Read `{scratchpad}/brief.md` first: it is your brief. Do **phase 1** on **`problems/rows-and-transposes/`** ("Points as Rows", 1100, linear algebra), a multi-step problem with variants. Edit only its `problem.md`, the `checkpoint.md` and `after.md` of its steps, and `figures.py` (the `*.vi.md` pages in phase 2). The owner is about to learn the skill `matrix-multiplication` with it, and will judge the result.

Read all its pages first, then say in one sentence for each page what its one lesson is, and cut to that. The lesson of the whole, as its gist and pages have it: data comes with one point per row, so the matrix that moves the points stands on the other side, transposed; a product's transpose is the product of the transposes in the other order; and the shapes tell which side is which. The first brief (about 770 words) and the last page after (about 950) are the longest pages of the bank: look there first for second lessons, second ways to say the same thing, and surveys of uses.

Concepts: `matrix-vector-product` exists (`shorts/`) and is what this problem builds on (`columns-of-a-matrix`, 800, teaches it): judge by the brief whether somebody at 1100 needs it opened. `dot-product` is being written right now by another agent; link it only if a page really leans on it. `matrix-multiplication` and `matrix-transpose` are what this problem teaches: no link. If a concept is missing, say so in your report.

Verify may also print complaints about other problems that are being rewritten at the same time: leave those.
## The same: `rotate-about-centre`

Read `{scratchpad}/brief.md` first: it is your brief. Do **phase 1** on **`problems/rotate-about-centre/`** ("Order of Composition", 1200, linear algebra), a multi-step problem with variants. Edit only its `problem.md`, the `checkpoint.md` and `after.md` of its steps, and `figures.py` (the `*.vi.md` pages in phase 2). The owner is about to learn the skill `matrix-multiplication` with it, and will judge the result.

Read all its pages first, then say in one sentence for each page what its one lesson is, and cut to that. The lesson of the whole, as its gist and pages have it: a product of matrices is one map after another, read from right to left, so the order matters; a turn about a point that is not the origin is move, turn, move back; and two rigid motions make one. The pages read after a step (about 620 to 840 words each, 18 figures in all) are where the second lessons, the second ways to say the same thing and the surveys of uses stand.

Concepts that exist, for you to judge by the brief: `homogeneous-coordinates` (one of this problem's `skills:`, but other problems teach it too and this one uses it to write a shift as a matrix, so a link goes with `assumes`), `plane-transformations` and `matrix-vector-product` (`shorts/`, much easier), `rigid-transform` (a rotation, then a shift; it says $R$ and $t$ of two readings, and that $t$ is not the position: check that it does not give away what the last step asks before you link it). `matrix-multiplication` is what this problem teaches: no link. If a concept is missing, say so in your report.

Verify may also print complaints about other problems that are being rewritten at the same time: leave those.
## What other problems quote from it: grep the titles in the bank first, and send this along with phase 1

One constraint for `rotate-about-centre` I had not given you: other problems quote it by its title, so these facts must still stand on its pages after your cuts: (1) for a turn about a centre, the last column is $c - Rc$, not $c$ nor $-c$ (`area-scale-and-inverse`); (2) a map with a shift gets a third row $(0, 0, 1)$, so that maps with shifts can be multiplied like any other matrices, with the word "homogeneous coordinates" (`area-scale-and-inverse`, `eliminate-by-hand`); (3) steps multiply into one matrix with the last step on the left, and another order is another matrix (`area-scale-and-inverse`, `where-the-camera-stands`, `one-map-two-bases`, `linear-maps-gate`). Its overview quotes *Points as Rows* for "you cannot swap its factors", which still stands there. Keep the rest of your cuts as you judge best.
## To the reviewer of the two

Read `{scratchpad}/review.md` first : it is your brief. Review `problems/rows-and-transposes/` ("Points as Rows", 1100) and `problems/rotate-about-centre/` ("Order of Composition", 1200): `problem.md`, every `checkpoint.md` and `after.md`, `figures.py`. The `*.vi.md` pages still belong to the old text, on purpose. The pages as they were are in `{scratchpad}/before/<slug>/`. `problems/convex-hull/` and `problems/camera-projection/` were shortened the same way: judge against them. The owner is about to learn the skill `matrix-multiplication` with these two, in this order, and will judge the result: read them as somebody who meets the product of matrices for the first time.

Points their writers left open for you:
- Both came down to about half (4243 to 2006 words, 17 to 10 figures; 4810 to 2510, 18 to 11). Too far anywhere? In particular: after step 1 of `rows-and-transposes` the wrong product `P @ M` stands only in numbers; its brief 1 went from 771 to 289 words and still has to define both the product and the transpose; after step 4 of `rotate-about-centre` and after steps 1 and 2 a second page went.
- What else can go? Quote it.
- Does the skill `matrix-multiplication` (a product as a composed map: order, associativity, block products) still come out of the two together, each thing said once and in the right place?
- Facts other problems quote by title must be plain to find: from `rows-and-transposes`, row of the left times column of the right, $(AB)^\top = B^\top A^\top$, $D^\top D$ as columns dotted with columns, a dot product as a row times a column, $(Ax) \cdot y = x \cdot (A^\top y)$; from `rotate-about-centre`, the last column $c - Rc$, the third row $(0, 0, 1)$, the last step on the left. The page after step 1 of `problems/where-the-camera-stands/` was changed by hand to quote the shorter rule: is it right (`git diff`)?
- Links: `homogeneous-coordinates` on brief 3 of the first and brief 2 of the second (there with `assumes`), `rigid-transform` on brief 3 of the second. The first writer left `matrix-vector-product` out (taught at 800) and misses a concept for a line as a vector $(a, b, c)$. Too few, too many, or right? Does `rigid-transform` give away what the last two steps ask?
- Figures: `chain` on very flat variants (7, 14, 25 of the first); `two_products` with the label "2Rc−c" over the red F (0, 3 of the second); the white space round the 3D figures; a quarter turn in step 2 of the second, which its writer did not look at.

Edit nothing.
## To the agent that wrote, with the review (phase 2): `rows-and-transposes`

The review of rows-and-transposes is in, nothing blocking: two variants worked by hand from the briefs agree, no brief gives more away, the facts other problems quote are plain to find, and the links are right (no concept for a line as $(a, b, c)$ is needed: brief 3 states the convention). The page of `where-the-camera-stands` you pointed at is corrected. Do phase 2 of your brief now: these fixes, then Vietnamese.

Fixes
1. Brief 2, the one real loss: "because $(AB)x = A(Bx)$" is a bare claim now, and nothing links "row times column" to "one map after the other" → the first sentence of the task becomes: "The product $AB$ is the matrix of the map "first $B$, then $A$": $(AB)x = A(Bx)$ for every vector $x$. You can see it in the columns: column $j$ of $AB$ is $A$ times column $j$ of $B$, the place where $B$ sends $e_j$."
2. After 2, `chain`: its last picture is a sliver on about 13 of 30 variants, `_flat` misses four of them, and the proof is the bracket equation → cut the figure, `chain()`, `flat_after` and its sentence; `_flat` and `_letter_plane` stay for `stored_maps`.
3. After 1: "Next" → only "What happens when two maps act on the table, one after the other?"; "must stand up as columns" → "must be written as columns".
4. Brief 1: "lying on its side" → "written as a row". Brief 3: "Two photos of one scene use this." → "Two photos of one scene lead to such a product."
5. After 4: "Vision uses exactly that." → "Vision uses this:"; cut ", however large the window is"; drop the "So" before "when you are not sure…".

Vietnamese (every `*.vi.md`, written new from the new English pages). Keep the terms the old Vietnamese pages of this problem use, one word for one thing throughout; "điểm ảnh" for pixel; "toạ độ" spelt so. The link: `homogeneous-coordinates`, whose title is "Toạ độ thuần nhất (homogeneous coordinates)".

After this `uv run judge/judge.py verify rows-and-transposes` must pass with no complaint about this problem at all. Look at several variants in both languages, the flat letters (7, 14, 25) among them. Report as the brief says.
