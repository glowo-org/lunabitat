## Reviewing multi-step problems made short, and their concepts (D-022, F-014)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`. Agents have each finished phase 1: the pages of {the problems}, and {the concepts, if any}. **Edit nothing**; report findings, which those agents apply before they translate into Vietnamese.

Their brief is `{scratchpad}/brief.md`: read it first, and `concepts/README.md`. The pages as they were are in `{scratchpad}/before/<slug>/`; the owner found their like too long, the lesson drowned.

How to look: the dev server runs at http://localhost:5173 (do not start or stop it). `node web/scripts/proof-sheet.mjs <slug> --v N --out {scratchpad}/review` writes every page of variant N as a PNG (look at the awkward variants too: 2D and 3D, forward and reverse), `{scratchpad}/concept-shot.sh <id>` a concept at the panel's width; Read them.

First, before you look at any concept, read each problem, page after page, as two learners:
- **One who knows the prerequisites.** Could they give an accepted answer to every step from the pages alone, pressing nothing? Work out two variants of each problem by hand from the briefs and compare with `ref.py`. Every guess you had to make is a finding.
- **One who forgot them.** After two or three sentences of a page, do they know what it teaches and why it matters? After an accepted step, does the page after it leave them with one clear thing, and ready for the next step? Now open the linked concepts: does each bring back what the page leans on, and do they get back to the problem quickly?

Then judge:
- **Focus**: what is on the page that is not its lesson, a convention, or the task? Quote it. What on the page before was worth keeping and is gone?
- **The opening**: does it say the goal of the whole problem, one idea that covers every step and answers the trouble the setting has just shown, in words the setting has prepared? Read as somebody who has seen none of the steps: do they know what it is and why to learn it? A string of what the steps do is a list in disguise. Is what the opening says one needs to know linked right there?
- **Meaning**: every convention and special case is still there and unchanged; `variants.py`, `variants.lock`, `ref.py`, `wrong/`, `fields:`, the labels and every number are identical (`git diff`); the Jinja branches are right on every variant.
- **Leaks**: no brief gives more away than it did; nothing on the page, in a caption or in a concept that is open before the problem is solved gives its solution away. `after_ac` holds what would.
- **Concepts**: true (work the examples and the signs out yourself, both ways of y); general, with no trace of one problem; the first sentence enough for a reminder; within the panel's width; links where they help. Against the bank: search for each new one by the words people use for it (`uv run judge/judge.py concept-catalog <word> "<a phrase>" …`): does another already say it under a different name? Run `concept-catalog --page <slug>` on each page: does it lean on a concept that exists and is not linked, or on one that is missing? And the other way round: is every link one the lesson needs, or is it a basic one that somebody at this rating surely knows?
- **Figures**: true to their numbers, readable, about the lesson; captions short.
- **Language**: plain English, no idioms; nothing vague or said twice.
- **Checks**: `uv run judge/judge.py verify {the problems}` (complaints about the `*.vi.md` pages are expected now) and `verify-concepts`; `python3 problems/briefs/tools/count-steps.py <slug>`.

Report per file: Blocking / Should fix / Nits, each with the line and a concrete replacement; what already passes; then the screenshots that show the result best. Say plainly whether each statement now does what the owner asked: shorter, the lesson in front.
