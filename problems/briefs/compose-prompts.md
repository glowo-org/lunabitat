# The prompts of a new problem, as sent for blocks 4 and 5 (PR 45)

Each problem gets these, in this form; only what is said about the problem itself changes. `brief-compose-45.md` and `brief-review-45.md` are `compose.md` and `compose-review.md`, filled in. The ideas file is the one the owner picked from.

## To the composer (Opus, effort xhigh)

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

# The first problem of a new subject: `one-token-at-a-time` (2026-12-26, approved)

## To the composer (Opus, xhigh)

Read `{scratchpad}/compose-one-token-at-a-time.md` first: it is your brief. You do **phase 1 only**: a fresh Opus agent does the review fixes and the translation later.

Compose **`one-token-at-a-time`** ("One Token at a Time", 800, subject `probability`, block `events-and-conditioning`, skills [probability-of-events, conditional-probability]). Your section in the ideas file has the plan: three checkpoints (add up lines; a smaller table; two words in a row). It is the first problem of its subject, so it leads the learner step by step and leans on nothing but fractions.

The bank has no problem about chance yet; `color-histogram` and `confusion-matrix` count into tables. The problem has **one situation**, a language model that writes a sentence word by word; keep to it. Say in one sentence what a token is, and then speak of words.

Leave Bayes' rule to the next problem, *What a Flag Is Worth* (not composed yet), and the word "independent" to *When Both Cameras Miss*. Your last after page names the first of them as what to practise next.

Concepts: `softmax-and-cross-entropy` says where such a table comes from; judge by the brief whether a page needs it. There is none for chance, and there should be none on your pages: it is your lesson.

Another agent works beside you on `problems/contrast-is-a-slope/`: verify may print complaints about it; leave them. Download nothing, delete nothing you did not create, start no dev server of your own. Do the work yourself, without starting other agents. Do phase 1 and report.

## To the reviewer (a fresh Opus agent, xhigh)

Read `{scratchpad}/compose-review-one-token-at-a-time.md` first: it is your brief. Review **`problems/one-token-at-a-time/`** ("One Token at a Time", 800, block `events-and-conditioning`, skills [probability-of-events, conditional-probability]), the first problem on probability in the bank. After it comes *What a Flag Is Worth* (Bayes' rule, not composed yet). The owner will solve it as the very first thing they do in probability since school: read it as somebody who knows fractions and percent and nothing more.

The composer's report, in full: `{scratchpad}/report-one-token-at-a-time.md`. In short:
- **Situation**, one, chosen by the owner: a language model that writes a sentence word by word.
- **Checkpoints**: 1. `either`, `neither`, `both` (another sentence, whose table is lost). 2. `ban`, `top` (top-p sampling). 3. `pair`, `some`.
- **Departures from the ideas file**: `top` asks about adjectives or nouns; in ck3 the second table hangs on the word, not on its kind, and the first table is that of ck1 after the sampler has left two words.

**Look at these too**:
- **What the briefs tell**: "The words that are left keep their proportions" and "the chances of all the lines together make 100%" (ck1, ck2), "the lines of every table make 100% again" (ck3). Which of these is a convention an answer needs, and which one hands over the step? The same for the last sentences of the overview's third paragraph.
- **The gist** stands in the problem list, before anybody has solved it: does it say how each step is done?
- **ck1, the lost table**: is it clear at the first reading why somebody would know three sums and not the table? Does the way it is written give the rule away, or leave a learner of this level with nothing to start from?
- **Top-p**: check the rule against how it is really done (the word that crosses the limit is kept), and the sentence on pictures made token by token.
- **ck3**: the sampler leaves two words, then four. Does this read naturally, or as an excuse for short tables? Is `full` after the noun an adjective for everybody, and is the note on it enough?
- **The pages after**: a second lesson anywhere? Quote it. The sentence on reinforcement learning: true, and in its place?
- **Every table as English**: would each word follow "The robot picked up the" (and the lost sentences) in good English, on all 30 variants? Is each word's kind right in that place (`can`, `clean`, `cold`, …)?
- The tree after ck3: do the lines reach their words?
- The composer left `lang` out of the figures: phase 2 adds it. The table words stay English in Vietnamese, since "starts with" hangs on them: is there anything else phase 2 must know?

Its proof sheets are in `{scratchpad}/scratch/one-token-at-a-time/`; put yours in `{scratchpad}/scratch/review-one-token-at-a-time/`. The web walk passes. Edit nothing in the repo; download nothing; delete nothing you did not create; start no dev server of your own; never open or print `web/.env`. Do the work yourself, without starting other agents. Another agent works on `problems/contrast-is-a-slope/` beside you: complaints of verify about it are not yours.

## To the agent that fixes and translates (another fresh Opus agent, high)

Read `{scratchpad}/compose-one-token-at-a-time.md` first. It was written for the composer of a new probability problem; you do its **phase 2** (review fixes, then the Vietnamese translation) for **`problems/one-token-at-a-time/`** ("One Token at a Time", 800, block `events-and-conditioning`). One Opus agent wrote it and another checked it.

The findings to apply are in `{scratchpad}/review-one-token-at-a-time.md`; the composer's report is `report-one-token-at-a-time.md` beside it.

The problem is untracked in git, so read the folder: `problem.md`, the checkpoints, `figures.py`, `variants.py`, `ref.py` and `wrong/`. Look at proof sheets as the brief says.

Then:
1. Apply every "Should fix" and every "Nit", with these decisions:
   - **Finding 2**: say the goal so that it still answers "how likely is anything the model may write", not only "how do I use a table".
   - **Finding 4**: the one sentence on pictures stays, where the reviewer puts it.
   - **Finding 7**: the two new wrong answers, with their rules in `variants.py`, written out, never imported. The locked variants stay as they are: run `lock` only if a rule rejects one, and say so.
   - **Finding 11**: the bank's wording on the overview; on the briefs one short line, "a number from 0 to 1, not a percent".
   - The situation is the owner's choice and stays.
2. Read the opening once more after the change, as somebody who has seen none of the checkpoints: it must not tell how a step is done.
3. Run `uv run judge/judge.py verify one-token-at-a-time` and the web walk (`node --env-file=web/.env web/scripts/e2e-attempt-refs.mjs http://localhost:5173 . one-token-at-a-time`). All agents share one test account and one judge there: a wait of a minute is normal, and if a walk dies with a socket error, wait and run it again. Never print `web/.env`.
4. Add `reviewer: Opus 5.6` under `composer:` in `problem.md`.
5. Translate as AUTHORING §2 **Translations** says. These are the first pages on probability in Vietnamese, so their words set the standard:
   - "xác suất" (probability), "biến cố (event)", "xác suất có điều kiện (conditional probability)"; the chance of one line of a table is its "khả năng", so that "xác suất của một biến cố là khả năng nó xảy ra" says something;
   - "token" stays; "mô hình ngôn ngữ (language model)", "bộ lấy mẫu (sampler)", "lấy mẫu top-p (top-p sampling)", "gạch bỏ" (cross out), "dòng" (line of a table), "tính từ" and "danh từ", "đường đi" (path in the tree);
   - the sentences the model writes and the words of the tables stay English, since "starts with" hangs on them: give each sentence a short Vietnamese gloss where it first stands, and `full` its own.
   Models of the voice: `problems/one-map-two-bases/` and `problems/rows-and-transposes/`, their `*.vi.md`. Words inside figures through `name(p, lang)`, template words through `show(p, lang)`; the reviewer lists where `kind2` slips past it. Keep the English output unchanged: snapshot `page` for all 30 variants once the English fixes are done, before you add `lang`, and compare after.
6. Report as the brief's phase 2 says, and what you did not apply and why.

Edit only `problems/one-token-at-a-time/`. Another agent works beside you on `problems/contrast-is-a-slope/`: complaints of verify about it are not yours. Download nothing, delete nothing you did not create, start no dev server of your own. Do the work yourself, without starting other agents. Do not commit.
