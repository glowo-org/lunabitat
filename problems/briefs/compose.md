## Composing a {subject} problem for the block `{block}` (M-007, D-020, D-021, D-022)

Repo `/home/glowo/Programming/lunabitat`, branch `{branch}`. Lunabitat is a Codeforces-style practice judge that leads from the foundations to three destinations: computer vision, reinforcement learning for large models, and generative modeling. The owner speaks Vietnamese and reads English as a second language. They practise these problems themselves. They know numpy and linear algebra up to the SVD; calculus and probability they had at school, and have forgotten the use of them.

You compose ONE new problem, in two phases. Do not commit. Write only in `problems/<your slug>/`. If a skill is missing from `problems/syllabus/{subject}.md`, stop and say so; do not add it.

### Your problem
Your problem's idea was proposed and picked by the owner. It is in `{ideas}`, under its slug; read the two rules of the form at its top too. That section gives:
- the title, rating, skills and checkpoints with their fields;
- the one idea the learner should come away with;
- the situation of every checkpoint;
- the nearest problems;
- the variant plan, the figures and the risks, with the wrong methods to catch.

Follow it. Where a detail turns out wrong or impractical when you build it (exact numbers, a field that could be guessed), change it and say why in your report. The situations are part of what the owner picked: when one does not work, keep to it as far as it goes and report it; do not replace it.

### Read first
- `problems/AUTHORING.md`, all of it. §2 is how a problem is written: format, answer checkpoints and variants, gates, **Focus**, **Voice**, **Figures**, **Multi-step texts** (the overview is an opening only, with no list or count of checkpoints) and **Translations**. It holds the lessons of every earlier review: follow it closely.
- The docstring at the top of `judge/judge.py` (the folder format) and of `judge/draw.py` (figures).
- `concepts/README.md`: what a concept is. The concepts there are, always searched in English: `uv run judge/judge.py concept-catalog <word> "<a phrase>" …` finds them; `uv run judge/judge.py concept <id>` prints one in full.
- Models:
  - `problems/split-along-a-line/`, `problems/rows-and-transposes/` and `problems/rotate-about-centre/`, every page of them: the models for length, voice and the goal in the opening.
  - `problems/columns-of-a-matrix/`: the model for figures, voice and widgets.
  - `problems/count-the-solutions/` and `problems/area-scale-and-inverse/`: multi-checkpoint answer problems with variants, modes, `show(p)` and figures.
  - `problems/eliminate-by-hand/`: matrices drawn as cells with `draw.matrix`.
  - `problems/response-curve-fit/`: a one-page code problem.
  - `problems/vectors-gate/`: the model of a gate.
- The nearest problems that your section names.

### What to write
- **Whoever has the skill must be fast** (the owner, 2026-12-26): a problem that costs somebody much time although they master its skill is not a good problem. The time belongs to the thought, not to typing, sums by hand, waiting for a run, or doing the same thing again. Where most of a checkpoint's time is not thought, cut it, or let the form of the answer carry it.
- **Frontmatter**: `subject: {subject}`, no tier, your rating, tags, `similar:`, `skills:`, `gist:` (one line), and `composer: Opus 5.6`.
- **Checkpoints** (answer kind):
  - `fields:`, a `label_<f>` for each field saying exactly what to type, `up_to_<f>` or `shape_<f>` where needed;
  - every page says what to submit and what passes.
- **Variants**:
  - `variants.py` makes 30 variants with small exact numbers that can be worked by hand, spread over the modes.
  - It rejects any variant on which one of your wrong answers would pass, and any on which a lazy method does: try them all by script (a value copied from the givens, 0, 1, one half, the largest entry). No example of how to type an answer is the answer of a variant, up to sign. Write that rule out; never import `ref.py` or `wrong/`.
  - Then `uv run judge/judge.py lock <slug>`.
- **ref.py and wrong/**:
  - `ref.py`, and one `wrong/wa_*.py` for each wrong method in your section, plus any others you find on the way.
  - Each must get WA on every variant.
  - Always one right at the pass mark, on the side that fails, and one for every rule of the input.
  - A test at the very edge of what the page promises is a literal, never computed (`1e-30`, not `10.0 ** -30`): computed, it comes out one rounding lower on another processor.
- **figures.py**:
  - Briefs draw the givens only, never what a field asks for and never a grid that lets the answer be counted off.
  - After pages show what the answer means.
  - Fixed example numbers must be no variant's values. A sentence or caption with a count or a comparison is checked by a script on all variants.
  - Where a picture in space shows a direction that the right-hand rule decides, or the order of some corners, the side it is seen from must agree with what the page says: check it with numbers (`draw.View(turn, tilt).page(…)`).
  - A widget only where dragging teaches something, and never with the variant's numbers in a brief.
- **Pages** (D-022): each page is about its own lesson only. What it assumes becomes words the learner can press: `[words](concept:id)` opens a short text in the panel on the right.
  - Tutor voice of §2: talk to the learner; plain words, no idioms. After two or three sentences the reader knows what the page teaches.
  - A claim about the field (what people do there, a usual value, where a thing is used) is looked up, never written from memory; name its source in your report.
  - **The overview** (`problem.md`): the setting, the goal, why the field it comes from needs it, the conventions of the whole problem. After the setting, two or three sentences say the goal of the whole problem: one idea that covers every checkpoint, answers the trouble the setting has just shown, and tells somebody who has not started why it is worth learning (`split-along-a-line`: "In this problem you make that move by hand"; `rows-and-transposes`: "The goal of this problem is to know where each `.T` goes, and why"). It never lists, counts or orders the checkpoints, and a string of what they do is such a list in disguise. Every word of the goal must have been prepared by the setting.
  - **A brief** (`checkpoint.md`): the idea of the step in two or three sentences, the definition or convention it needs, the learner's numbers, what to submit. It does not teach the method, and a learner who knows the prerequisites solves it without pressing anything: every convention an answer needs is there, stated and not explained. A tiny worked example only where a definition is new, with numbers no variant has. A brief says what a thing is, never how it is had: a formula that leaves only arithmetic goes to the page after.
  - **The page after** (`after.md`): one lesson. The rule, with the learner's own numbers in it; why it holds, in the shortest form that convinces; the slip people make, if there is one; one sentence that leads to the next step. Where one of the three destinations uses it: one place, in a sentence or two. A second consequence, a second way to see the same thing, a survey of uses: leave out. The last one names what to practise next.
  - **Length**: the finished problems of blocks 1–5 have about 300 words on the overview, 370 on a brief and 350 on a page after, and about 11 figures in all. That is the aim, not a limit; a page over 550 words needs a reason in your report. One figure on a brief, two at the most; the same on a page after.
  - **Link few.** Only the concepts without which the lesson cannot be followed, or that somebody at this rating may well have forgotten: usually one to three for the whole problem, on the page that needs them first. What a much easier problem teaches is named without a link, with one exception: **what the overview says the learner needs to know ("You need the dot product") is linked right there**, whatever its rating. Another problem is named by its exact title in italics (`*Where the Basis Lands*`): the web makes it a link.
  - **Use the concepts there are.** Search by two or three words people use, and read a concept in full before you link it. If none brings back what the page leans on, do not write one and do not explain it on the page: name it, and say in your report which concept is missing, the words you searched, and which words would carry the link.
  - **Never link what the problem teaches.** But a skill in its `skills:` that another problem teaches is a prerequisite here: link it, and list it in `assumes: [id, …]` of `problem.md`. A concept that would give the answer away goes into `after_ac: [id]` and is linked on the page after.
- **Hints** are not yours: another agent writes them once the pages are final. No `## Note` that says how to go about the question.
- **A gate** checks, it does not teach. Its overview says in one sentence what the gate is for, that its questions come without explanations, and what to do when one does not pass. A brief has the givens, one figure of them, the words it uses defined, the form of the answer, and nothing about how to find it. No hints and no widget, and no concept links on its overview and briefs. A page after has the learner's own numbers, what the result means, one slip, a different one on every page, and the practice problem of the skill by its title.
- **Look at the worst variants** on proof sheets: every mode, the smallest and largest numbers, a slope near 0, a chance near 0 or 1, and so on. Fix what you see.

### Tools
- `uv run judge/judge.py verify <slug>` must pass.
- `uv run judge/judge.py page <slug> --variant N` prints the pages.
- The dev server runs at http://localhost:5173; do not start or stop it.
  - `node web/scripts/proof-sheet.mjs <slug> --v N [--page K] --out <dir>` writes a PNG per page. Read them, under `{scratchpad}/<slug>/`.
  - Walk the problem through the web as the test account: `node --env-file=web/.env web/scripts/e2e-attempt-refs.mjs http://localhost:5173 . <slug>`; for a one-page code problem use `web/scripts/e2e-problems.mjs` with the same arguments. Never print `web/.env`.

### Phase 1, now: compose, then report and stop
Your report covers:
- the files and skills;
- the checkpoints and their fields; for each checkpoint, how many minutes somebody fluent needs, and on what they spend them;
- the variant modes, and how the numbers stay exact;
- how each wrong answer fails, and which variants were rejected;
- the figures: where they are and what they show;
- the awkward variants you looked at;
- the words on every page, and the reason for a page over 550;
- for a code problem, one script that holds the reference and its largest test and prints the time, made to run from stdin alone: the orchestrator times it on the Pi, where the site judges, before the limit is settled;
- the concepts you linked, and those that are missing;
- anything in `draw.py` that got in the way. Report it; do not edit `judge/`;
- 3–4 screenshot paths.

A reviewer will then look at your work.

### Phase 2: fixes, then Vietnamese (done by a fresh Opus agent, not the composer: the owner's process, 2026-12-18)
1. Apply the review's findings.
2. Translate every page into Vietnamese as §2 **Translations** says:
   - `problem.vi.md`, `checkpoint.vi.md` and `after.vi.md`;
   - figure words go through `name(p, lang)`, template words through `show(p, lang)`.
3. Keep the English output unchanged: snapshot the `page` output before you add `lang` to the figures, and compare after.
4. Check `--lang vi` on several variants and every mode, and read a few proof sheets with `--lang vi`.
5. Report again: what changed, how you checked the English, and 3–5 Vietnamese terms you were unsure of.
