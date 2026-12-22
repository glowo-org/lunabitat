# Concepts

What a page assumes the learner knows, one short text each (D-022, F-014). A page names the concept in passing and links the words; a press opens this text in the panel on the right, beside the page. So a statement stays about its own lesson, and somebody who forgot a prerequisite does not have to leave.

The reader met this once and forgot it, or knows it under another name. Read one time, it comes back, and they return to the problem. It is not a lesson.

## A file

`concepts/<id>.py`; the format is in `judge/concepts.py`. The summaries of Shorts (`shorts/<skill>/_summary.py`) are concepts too, with the skill as their id: link those instead of writing a second text about the same thing.

Before you write one, look for it, in English:

- `uv run judge/judge.py concept-catalog <word> "<a phrase>" …` searches names, other names, skills and texts; what does not match is given as ids. Without words it prints every concept on one line.
- `uv run judge/judge.py concept-catalog --page <slug>` lists the concepts a problem names and does not link.
- `uv run judge/judge.py concept <id>` prints one in full; `/dev/concepts` on the dev server shows them with their figures.

If one already says it under another name, link that one, and add the word you searched to its `ALSO`. In a batch, the orchestrator decides which concepts are written, and one agent writes them all, so that no two agents write the same one.

## How to write it

- **The first sentence says what it is**, in plain words. Somebody who only needed a reminder stops there.
- Then the rule or the formula, a tiny example with numbers, and the trap, if there is one. Up to 150 words of English (verify counts; a formula is one word).
- **One concept, one thing.** Name it by its usual name: `percentile`, not `percentile-for-stretching`.
- **`ALSO`**: what else people call it, in English only, for the search: synonyms, British and American spellings, the numpy or textbook name. Not topics (`filtering`, `geometry`), and never a name another concept has (verify checks): then one of the two is too many, or the name too wide.
- **Written for every page that will need it.** Never mention a problem, its data or its conventions. A convention that differs between fields (which way $y$ points, how a percentile falls between two values) is told with its variants: the page says which one it uses.
- **Enough to go on with the problem that links it.** Read the page, then the concept: nothing the page leans on may be missing.
- One figure or widget when a picture says it faster than the text (`judge/draw.py`, as on problem pages: colours by role, nothing overlapping). It must read at the width of the panel, about 370 pixels.
- **Links** to other concepts, `[words](concept:id)`, once each, where the text leans on them or where they are the wider subject. A concept that does not exist yet is named without a link.
- An algorithm: the idea, the steps in words, what it costs. No code.
- English in plain words, for a reader whose second language it is, and Vietnamese beside it, natural rather than literal, with the English term in brackets where it is the one people use.

## A concept that would give a solution away

A problem names the algorithm that solves it, and lists it in `after_ac:` of its `problem.md`: the link shows with a lock and opens once the problem is accepted. The skills a problem teaches are shut the same way. A skill it only uses, and another problem teaches, is a prerequisite: link it, and list it in `assumes:` of the `problem.md`, which opens it (`sobel-magnitude` teaches the gradient and assumes `cross-correlation`, which `conv2d-same` teaches). The concept itself is written as any other: elsewhere it is a plain prerequisite.
