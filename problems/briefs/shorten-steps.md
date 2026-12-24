## A multi-step problem made short, with what it assumes in the panel beside it (D-022, F-014)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`: a Codeforces-style practice judge for computer vision, with the mathematics under it. Do not commit, and edit only the files your prompt names; other agents work beside you.

### Why
The owner (Vietnamese; English is their second language) found that statements which teach their prerequisites drown their lesson: "when the lesson does not stand out, the learner needs longer to see what the problem is for and to draw the lesson from it, so the pictures work against them." Fifteen one-page CV problems were rewritten short, then three linear-algebra problems with steps (`split-along-a-line`, `rows-and-transposes`, `rotate-about-centre`), and the owner approved those three. The other linear-algebra problems have the trouble in another place: they were long from the start, most of all the pages read after a step is accepted, and they carry up to twenty figures.

So: **each page is about its own lesson only**. What it assumes becomes words the learner can press: `[words](concept:id)` opens a short text in the panel on the right.

### Read first
- `concepts/README.md`: what a concept is and how to write one. `judge/concepts.py`: the format and the checks.
- The concepts there are, always searched in English: `uv run judge/judge.py concept-catalog --page <slug>` lists those a problem names and does not link (a hint, not a list to link); `concept-catalog <word> "<a phrase>" …` finds them; `uv run judge/judge.py concept <id>` prints one in full.
- `docs/project/decisions/D-022-de-gon-va-cua-so-khai-niem.md` (Vietnamese): the owner's four rules.
- `problems/AUTHORING.md` §2, for **Focus**, **Multi-step texts**, **Answer checkpoints and variants**, **Formulas in LaTeX**, **Translations**, and the drawing rules of **Figures**. Where §2 asks a page to explain more, this brief wins.
- `judge/draw.py`: docstring and signatures.
- Models of the length and the voice, every page of them: `problems/split-along-a-line/`, `problems/rows-and-transposes/`, `problems/rotate-about-centre/`. Their openings are the model for the goal.

### The pages
- **Start from the current page.** Keep its sentences where they are good; cut, do not rewrite for its own sake.
- **The overview** (`problem.md`): the setting, the goal, why vision needs it, the conventions of the whole problem. After the setting, two or three sentences say the goal of the whole problem: one idea that covers every checkpoint, answers the trouble the setting has just shown, and tells somebody who has not started why it is worth learning (`split-along-a-line`: "In this problem you make that move by hand"; `rows-and-transposes`: "The goal of this problem is to know where each `.T` goes, and why"). To find it, read every `after.md` and ask what they have in common. It never lists, counts or orders the checkpoints, and a string of what they do ("what it does to a product and to a dot product") is such a list in disguise. Read the opening once as somebody who has seen none of the checkpoints: every word of the goal must have been prepared by the setting.
- **A brief** (`checkpoint.md`): the idea of the step in two or three sentences, the definition or convention it needs, the learner's numbers, what to submit. It does not teach the method, nor give more away than it does today. What was said on the page before is not said again.
- **The page after** (`after.md`): one lesson. The rule, with the learner's own numbers in it; why it holds, in the shortest form that convinces; the slip people make, if there is one; one sentence that leads to the next step. Where vision uses it: one place, in a sentence or two. A second or third consequence, a second way to see the same thing, a survey of uses: cut. A second page (`<!-- page -->`) only if the next step cannot be done without it.
- **The lesson first**: after two or three sentences the reader knows what this page teaches.
- **A learner who knows the prerequisites solves it without pressing anything.** Every convention needed to be accepted stays: the order of the entries, signs, what form an answer may take. A convention is stated, not explained.
- **A prerequisite is named, not explained**, and linked once per page, where it first appears.
- **Link few.** Only the concepts without which the lesson cannot be followed, or that somebody at this rating may well have forgotten: usually one to three for the whole problem, on the page that needs them first. What a much easier problem teaches is named without a link, with one exception: **what the overview says the learner needs to know ("You need the dot product") is linked right there**, whatever its rating. Another problem is named by its exact title in italics (`*Where the Basis Lands*`): the web makes it a link.
- **Use the concepts there are.** Search by two or three words people use, and read a concept in full before you link it. If none brings back what the page leans on, do not write one and do not explain it on the page: name it, and say in your report which concept is missing, the words you searched, and which words would carry the link.
- **Never link what the problem teaches.** But a skill in its `skills:` that another problem teaches is a prerequisite here: link it, and list it in `assumes: [id, …]` of `problem.md`.
- **A gate** does not teach, it checks: no concept links on its overview and its briefs (the owner, 2026-12-24); a page after may have one, where it leans on something outside the skills of the gate.
- **Hints** are not yours: another agent writes them once the pages are final (`problem-hints.md`). Leave a `## Note` that says how to go about the question where it is, short.
- **Figures**: on a brief, the one of the learner's numbers, and one of the idea at the most; on a page after, one, two at the most. A widget counts as a figure, and stays where dragging shows the lesson better than words. Captions of one or two short sentences. Remove from `figures.py` what no page shows any more.
- **Length**: `python3 problems/briefs/tools/count-steps.py <slug>` compares every page with what it was. No page grows. Aim at about two thirds for a brief and about half for a page after; a page that needs every sentence it has may stay, and you say why.

### What must not change
Learners are in the middle of attempts at these problems. `variants.py`, `variants.lock`, `ref.py`, `wrong/`, `fields:`, `label_*`, `shape_*`, `up_to_*` and every number stay as they are. The Jinja branches (2D or 3D, forward or reverse) stay correct on every variant; what only a cut sentence used goes from `show(p)` too, if nothing else needs it.

### Tools
- The dev server runs at http://localhost:5173; do not start or stop it. `/dev/pages/<slug>?v=N` shows every page of variant N as the learner sees it, its links working; `/dev/concepts?id=<id>` a concept at the width of the panel (both take `&lang=vi`). The server keeps pages for about ten seconds.
- Screenshots to look at: `node web/scripts/proof-sheet.mjs <slug> --v N [--lang vi] --out {scratchpad}/shots` saves each page as a PNG; for concepts `{scratchpad}/concept-shot.sh <id> [vi]`. Read the PNGs, of the awkward variants too, not only of variant 0.
- `uv run judge/judge.py verify <slug>` and `uv run judge/judge.py verify-concepts [id…]` must pass. A caption holds no `[` or `]`.

### Two phases
1. **English, and the figures.** Report, then stop: a fresh agent reviews. The `*.vi.md` pages still belong to the old text until phase 2, so verify complains about them (figures, links, page breaks): expected in phase 1, and nothing else may fail.
2. When the review comes: apply it, then **Vietnamese** (every `*.vi.md`; the `"vi"` texts of a concept), as §2 **Translations** says: natural, plain, the English term in brackets at its first use where people use it, "điểm ảnh" for pixel. The same links in both languages. Check with `--lang vi`. Report again.

### Report (short)
What you kept, cut and moved, page by page; the output of `count-steps.py`; the concepts you linked, and those that are missing; the figures left and what each shows; the variants you looked at; anything that got in the way in `judge/` or `web/` (say what would help; do not edit them); the paths of the screenshots that show the result. In phase 2 also three to five Vietnamese terms you were unsure of.
