## Reviewing the pilot: two short statements and six concepts (D-022, F-014)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`. Three agents have each finished phase 1: the statements of `problems/contrast-stretch/` and `problems/convex-hull/`, and the first six files of `concepts/`. **Edit nothing**; report findings, which those agents apply before they translate into Vietnamese.

Their brief is `{scratchpad}/brief.md`: read it first, and `concepts/README.md`. The statements on `main` are `{scratchpad}/<slug>.main.md`; the owner called them precise, only without a picture.

How to look: the dev server runs at http://localhost:5173 (do not start or stop it). `node web/scripts/proof-sheet.mjs <slug> --out {scratchpad}/review` writes the page as a PNG, `{scratchpad}/concept-shot.sh <id>` a concept at the panel's width; Read them.

First, before you look at any concept, read each statement as two learners:
- **One who knows the prerequisites.** Could they write an accepted solution from the page alone, pressing nothing? Write your own `solve` for each from the page and run it (`uv run judge/judge.py run <slug> <file>`, the file in {scratchpad}/review/). Every guess you had to make is a finding.
- **One who forgot them.** After two or three sentences, do they know what this problem teaches and why it matters? Now open the linked concepts: does each bring back what the page leans on, and do they get back to the problem quickly?

Then judge:
- **Focus**: what is on the page that is not its lesson, a convention, or the task? Quote it. What on `main` was worth keeping and is gone?
- **Meaning**: every constraint, convention and special case of `main` is still there and unchanged; `## Task`, the `def solve` line and the code of `## Example` are identical.
- **Leaks**: nothing on the page, in a caption or in a concept that is open before the problem is solved gives its solution away. `after_ac` holds what would.
- **Concepts**: true (work the examples and the signs out yourself, both ways of y); general, with no trace of one problem; the first sentence enough for a reminder; within the panel's width; links where they help. Against the bank: search for each new one by the words people use for it (`uv run judge/judge.py concept-catalog <word> "<a phrase>" …`): does another already say it under a different name? Run `concept-catalog --page <slug>` on each page: does it lean on a concept that exists and is not linked, or on one that is missing? And the other way round: is every link one the lesson needs, or is it a basic one that somebody at this rating surely knows?
- **Figures**: true to their numbers, readable, about the lesson; captions short.
- **Language**: plain English, no idioms; nothing vague or said twice.
- **Checks**: `uv run judge/judge.py verify contrast-stretch convex-hull` (complaints about `problem.vi.md` are expected now) and `verify-concepts`; `gen.py`, `ref.py`, `visual.py`, `wrong/` untouched (`git status`); `python3 {scratchpad}/count.py <slug>`.

Report per file: Blocking / Should fix / Nits, each with the line and a concrete replacement; what already passes; then the screenshots that show the result best. Say plainly whether each statement now does what the owner asked: shorter, the lesson in front.
