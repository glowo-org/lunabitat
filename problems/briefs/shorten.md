## Pilot: a short statement, with what it assumes in the panel beside it (D-022, F-014)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`: a Codeforces-style practice judge for computer vision. Do not commit, and edit only the files your prompt names; other agents work beside you.

### Why
The owner (Vietnamese; English is their second language) compared three versions of two CV problems. The one on `main` was "precise, and enough to understand, as long as the learner knows the prerequisites"; it only lacked a picture. The current one is up to five times as long: it teaches the prerequisites, with figures of them, and the lesson drowns. "When the lesson does not stand out, the learner needs longer to see what the problem is for and to draw the lesson from it, so the pictures work against them."

So now: **the statement is about its own lesson only**, close to the text on `main`, with one figure of that lesson. What it assumes becomes words the learner can press: `[words](concept:id)` opens a short text in the panel on the right.

### Read first
- `concepts/README.md`: what a concept is and how to write one. `judge/concepts.py`: the format and the checks.
- The concepts there are, always searched in English: `uv run judge/judge.py concept-catalog --page <slug>` lists those a page names and does not link, with the easiest problem that teaches each (a hint, not a list to link); `concept-catalog <word> "<a phrase>" …` finds them by name, other names, skill and text, and gives the rest of the bank as ids; `uv run judge/judge.py concept <id>` prints one in full.
- `docs/project/decisions/D-022-de-gon-va-cua-so-khai-niem.md` (Vietnamese): the owner's four rules.
- `problems/AUTHORING.md` §2, for **Formulas in LaTeX**, **Translations**, and the drawing rules of **Figures** (colours by role, nothing overlapping, `draw.py`'s helpers). Where §2 asks a statement to explain more (its **Voice** paragraph, "a page about something that can be drawn shows it", "every name a figure writes is defined on its page"), this brief wins.
- `judge/draw.py`: docstring and signatures.

### The statement
- **Start from the text on `main`** (`{scratchpad}/<slug>.main.md`), not from the current page. Keep its sentences where they are good. Change one only to make it clearer, to make room for the figure, or to drop what a concept now holds.
- **The lesson first**: after two or three sentences the reader knows what this problem teaches and why it matters.
- **A learner who knows the prerequisites solves it without pressing anything.** Every convention needed to be accepted stays on the page: which percentile rule, which way $y$ points, the start of a list, ties, special cases. A convention is stated, not explained.
- **A prerequisite is named, not explained**, and linked once, where it first appears. The linked words are the ones the sentence needs; they need not be the concept's title.
- **Link few.** Only the concepts that matter most here: those without which the lesson cannot be followed, or that somebody at this rating may well have forgotten. Usually one to three. What the page only mentions in passing, or what a much easier problem teaches (an 800 skill on a 1400 page), is named without a link.
- **Use the concepts there are.** Search for each prerequisite by two or three words people use for it, and look through the ids that are left: it may stand under another name. Read a concept in full before you link it: does it bring back what this page leans on? If none does, do not write one and do not explain it on the page: name it without a link, and say in your report which concept is missing, the words you searched, and which words would carry the link.
- **Never link what the problem teaches.** An algorithm that solves it is named in `## Note` in one sentence, without its steps, linked, and listed in the frontmatter: `after_ac: [id, …]`. It opens once the problem is accepted.
- **Link what the problem only uses, even when it is in its `skills:`.** That list holds what the problem teaches and what it uses. A skill that another problem teaches is a prerequisite here: link it where it first appears, and list it in the frontmatter, `assumes: [id, …]`, which opens it.
- **One figure, two at the most**, each about the lesson, captions of one or two short sentences. A figure of a prerequisite belongs to its concept.
- **Length**: at most 1.5 times `main`, captions and code apart: `python3 {scratchpad}/count.py <slug>`. Shorter is better; where `main` itself explains a prerequisite, come out below it.
- `## Task` with its one-line `def solve(...)`, every constraint, and the code of `## Example` stay exactly as they are. `gen.py`, `ref.py`, `visual.py` and `wrong/` are not touched.

### Tools
- The dev server runs at http://localhost:5173; do not start or stop it. `/dev/pages/<slug>` is a page as the learner sees it, its links working; `/dev/concepts?id=<id>` a concept at the width of the panel (both take `&lang=vi`). The server keeps pages for about ten seconds.
- Screenshots to look at: `node web/scripts/proof-sheet.mjs <slug> [--lang vi] --out {scratchpad}/shots` for a page; for concepts `{scratchpad}/concept-shot.sh <id> [vi]`, which prints the PNG's path. Read the PNGs.
- `uv run judge/judge.py verify <slug>` and `uv run judge/judge.py verify-concepts [id…]` must pass.

### Two phases
1. **English, and the figures.** Report, then stop: a fresh agent reviews.
2. When the review comes: apply it, then **Vietnamese** (`problem.vi.md`; the `"vi"` texts of a concept), as §2 **Translations** says: natural, plain, the English term in brackets at its first use where people use it, "điểm ảnh" for pixel. The same links in both languages. Check with `--lang vi`. Report again.

### Report (short)
What you kept, cut and moved; the word count; the concepts you linked, and those that are missing; the figures and what each shows; what you looked at; anything that got in the way in `judge/` or `web/` (say what would help; do not edit them); the paths of the screenshots that show the result. In phase 2 also three to five Vietnamese terms you were unsure of.
