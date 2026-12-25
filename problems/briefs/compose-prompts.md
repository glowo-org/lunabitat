# The prompts of a new problem, as sent for blocks 4 and 5 (PR 45)

Each problem gets these, in this form; only what is said about the problem itself changes. `brief-compose-45.md` and `brief-review-45.md` are `compose.md` and `compose-review.md`, filled in. The ideas file is the one the owner picked from.

## To the composer (Fable, effort high)

Read `{scratchpad}/brief-compose-45.md` first: it is your brief. You do **phase 1 only**: a fresh Opus agent does the review fixes and the translation later.

Compose **`what-a-fit-can-reach`** ("What a Fit Can Reach", 1300, block `least-squares`, skills [projection-matrix, qr-least-squares]). Your section in the ideas file has the plan: four checkpoints (onto one direction; onto two columns; with orthonormal columns, Q and R by Gram–Schmidt, x from Rx = Qᵀb; leverage). It builds on:
- `best-fit-by-hand` ("The Line Nobody Is On", landed): least squares, normal equations, centring. Its last after page names your title as the next problem.
- `straighten-a-frame` ("Six Numbers, One Rotation", Gram–Schmidt, being composed now).

Do not repeat them. The ideas file flags two risks: the projection onto the constant patch is guessable (use the template mode or weight it), and projecting on each column separately is right only for orthogonal columns. `| tex` sets `\tfrac` rows apart.

Do phase 1 and report.

## To the composer of a gate

Read `{scratchpad}/brief-compose-45.md` first: it is your brief. You do **phase 1 only**: a fresh Opus agent does the review fixes and the translation later.

Compose **`orthogonality-gate`** ("A Marker, Checked", 1300), the **gate** of block `orthogonality`, skills [basis-and-dimension, change-of-basis, gram-schmidt, orthogonal-matrices]. Your section in the ideas file has the plan: one square fiducial marker in front of a camera, four checkpoints.

**Gate rules** (AUTHORING §2, and see the gates `problems/linear-systems-gate/`, `problems/vectors-gate/`, `problems/linear-maps-gate/`):
- One answer checkpoint per skill of the block. Each `checkpoint.md` names its one skill in its own frontmatter (`skills: [basis-and-dimension]`, …); verify checks this, and the roadmap reads it.
- A gate checks; it does not teach. Briefs are short, carry figures of the givens only and no widget. After pages show what the answer means and name, by title, the practice problem to go back to.

**The block's practice problems, all landed: read them, use none of their numbers.**
- *A Grid of Your Own* (`coordinates-in-a-basis`): basis-and-dimension.
- *Same Map, Other Axes* (`one-map-two-bases`): change-of-basis.
- *The Transpose Leads Back* (`where-the-camera-stands`): orthogonal-matrices.
- *Six Numbers, One Rotation* (`straighten-a-frame`): gram-schmidt. There the triangular factor is called T.

**From the ideas file:**
- ck4 shows ck3's answer, as `linear-systems-gate` does from checkpoint 2 on.
- In ck2, a mirror D gives an M equal to its own inverse, so reject variants where E⁻¹DE = EDE⁻¹.

`draw.py` has `Plane.sheet/lattice/walk(start=…)`, and `| tex` spaces fraction rows. Do phase 1 and report.

## To the reviewer (a fresh Opus agent, effort high)

Read `{scratchpad}/brief-review-45.md` first: it is your brief. Review **`problems/what-a-fit-can-reach/`** ("What a Fit Can Reach", 1300, block `least-squares`, skills [projection-matrix, qr-least-squares]). It follows *The Line Nobody Is On* (`best-fit-by-hand`, landed) and uses Gram–Schmidt from *Six Numbers, One Rotation* (`straighten-a-frame`, being fixed now; there the triangular factor is called T).

The composer's notes, in short:
- **Story**: a patch of three pixels and the patterns removed from it.
- **Checkpoints**:
  1. One direction: `P`, `left`.
  2. Two columns: `P`, `p`, `e`.
  3. Orthonormal columns: `Q`, `R`, `w` from Rw = Qᵀb, on ck2's A and b.
  4. Leverage: `lev`, and `move`, a 4-vector of how far each fitted row moves.
- **Departures from the ideas file**:
  - ck1 has no constant-patch mode; the all-thirds matrix is only the example, and `wa_mean_subtracted` catches copying it.
  - ck4 asks a 4-vector instead of a scalar.
  - The unknowns are `w`.
  - It names R against straighten-a-frame's T in one sentence.
- **Its doubts**:
  - ck3 repeats Gram–Schmidt, and `w` can also come from the normal equations.
  - ck2 by the formula is the heaviest hand work: det AᵀA goes up to 324. Check that it is feasible.
  - `frame_paper` on flat frames (v2, v9, v22, v23, v29) is the weakest figure.
  - `two_lines` on v6 and v8 looks like scatter.
  - Patches have negative entries ("measured from a middle gray").
  - The after pages cite *A Fit That Must Not Square* and *When the Data Cannot Decide*. Both are titles of problems in this batch: the second is being composed, the first is not started yet.
- **Private helpers** (`_view`, `_scene`/`_piece`, `_bars`): draw.py helpers for these come after this batch, so do not count them as findings.

Its screenshots and contact sheets are in `{scratchpad}/what-a-fit-can-reach/` and `{scratchpad}/wafcr/sheets/`.

## To the agent that fixes and translates (another fresh Opus agent, effort high)

The orchestrator writes the review's findings to the file this prompt names.

Read `{scratchpad}/brief-compose-45.md` first. It was written for the composer of a new linear-algebra problem; you do its **phase 2** (review fixes, then the Vietnamese translation) for **`problems/what-a-fit-can-reach/`** ("What a Fit Can Reach", 1300, block `least-squares`). A Fable composer wrote it and an Opus reviewer checked it.

The findings to apply are in `{scratchpad}/review-findings-what-a-fit-can-reach.md`.

The problem is untracked in git, so read the folder: `problem.md`, the checkpoints, `figures.py`, `variants.py`, `ref.py` and `wrong/`. Look at proof sheets as the brief says.

Then:
1. Apply the findings.
2. Re-lock when `variants.py`'s draw changes; findings 2 and 5 change it. A new field `c` in ck3 means `fields:`, labels, `ref.py` and the wrong answers grow too.
3. Run `uv run judge/judge.py verify what-a-fit-can-reach` and the web walk (`node --env-file=web/.env web/scripts/e2e-attempt-refs.mjs http://localhost:5173 . what-a-fit-can-reach`). Never print `web/.env`.
4. Translate as AUTHORING §2 **Translations** says. Keep the English output unchanged: snapshot `page` for all 30 variants once the English fixes are done, before you add `lang`, and compare after.
5. Report as the brief's phase 2 says.

Do not commit.
