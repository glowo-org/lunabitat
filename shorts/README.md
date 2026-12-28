# Short questions

Questions that take 10 to 30 seconds (F-012). They keep a skill alive that the learner got by solving a whole problem: the web picks one by what is about to fade, the learner answers, and the answer updates the memory of that skill (M-009). They do not teach and do not prove mastery; problems and block gates do.

One question is one Python file, `shorts/<skill>/<name>.py`, where `<skill>` is an id from `problems/syllabus/`. `judge/shorts.py` documents every field. The shortest way in is to read `matrix-vector-product/one-entry.py` (number), `linear-combinations/line-or-plane.py` (choice, with words that change with the version), `plane-transformations/which-picture.py` (pictures), `plane-transformations/turn-about-a-point.py` (order), `linear-combinations/first-slip.py` (line) and `orthogonal-matrices/keeps-lengths.py` (multi).

```bash
uv run judge/judge.py verify-shorts [skill…]   # the checks; CI runs them on all
uv run judge/judge.py shorts [skill…]          # what the web gets, keys included
```

**Moving or renaming a question** draws other numbers for it, since they come from its name. So it keeps its first name as its seed, `SEED = "luma/pure-colour-order"`: its versions stay the ones that were reviewed and that the learner's answers were stored with. A new question has no `SEED`, and does not take a name that another has as its seed (verify checks). What the learner answered and reported is stored under the name and the skills too: a move needs a migration (`web/migrations/013_new_maps.sql` is one).

With the dev server up, `/dev/shorts?skill=<skill>&n=3` shows each question with its key and its slips (`&lang=vi` for Vietnamese, `&v=K` for other versions).

## What makes a good one

- **It can be understood by somebody who has forgotten the skill.** That is who gets it. An AC on a problem weeks ago does not mean the idea stuck, so the question says plainly what is there, what is done to it and what is asked. No loose names ("a bar crosses the image": which bar, made of what?). And no concept the learner may never have met: "four descriptors" stopped somebody who knew the dot product well, and See why did not say what a descriptor is (the owner, 2026-12-24). Leave such a word out, or explain it in half a sentence where it stands; one problem of the skill using it is not enough, the learner may have solved another.
- **A picture only where words are not enough** to say what the situation is (the owner, 2026-12-18): which of four masks, where two arrows end. Where a plain sentence does it, the sentence is better: name the thing, where it is and how large it is. Binary images are drawn with `draw.bitmap` (white is 1).
- **One idea, one screen.** Read in 5 seconds, answered in 10 to 30, without paper. Arithmetic a person does in the head: small integers, quarters, halves. No scrolling, no chain of steps.
- **It makes the learner recall or decide**, not recognise a phrase. Prefer "what does this do", "which one cannot be", "what went wrong" to "what is the definition of". If it can be answered without the skill (the longest option, the only one with the right shape, the odd sign), rewrite it.
- **Every wrong option is a mistake somebody makes**, and its slip says which: "Those are the rows of $A$. The walk goes along its columns." A `number` question names its likely wrong numbers in `SLIPS`. The wrong answers of the problems that train the skill (`problems/*/checkpoints/*/wrong/wa_*.py`) are a ready list of such mistakes. No filler options, no jokes, no "all of the above".
- **Exactly one key**, whatever the learner assumes. Say what is needed ($y$ up or down, "always", "for any $P$ and $Q$").
- **`WHY` gives the reason in one or two sentences**, so a wrong guess still leaves something. Show the numbers of this version rather than a rule in words that reads two ways ("every integer below 256 divided by 5"). It must hold for every version.
- **When more things fit than the options hold, say so** (the owner, 2026-12-28, who looked for row 4 when rows 2 to 4 fitted and only 2 and 3 were offered). The question asks about "the four rows below", and `WHY` names everything that fits, then what of it was among the options. Otherwise the learner looks for the missing one and doubts a right answer.
- **Numbers come from `make`**, the key is computed, and `check(p)` gets to it another way (the definition, numpy, brute force over the options). Never type a key by hand where code can work it out.
- **Only what the skill and its prerequisites cover.** A question that needs another skill lists it in `ALSO`, and is then asked only to somebody who has learnt both. These mixed questions are valuable: aim for one or two per skill.
- **Tie it to vision where it comes naturally**: a pixel, a blend, an image that turns on a screen.
- **The key must not stand out** without the skill: not the only even split, not the only option that repeats a number from the question, not the same two options in every version, and in a `line` question not the only line of its kind (the one without `max`) or always the same line.
- **Say the convention the key rests on** when a careful reader could take another one ("a class missing from both should get IoU 1").
- **Figures**: draw bars with `polygon`, not with thick segments (their round ends cover the labels), and give words `upright=True`, or they are set as maths. If you cannot look at a figure, say so when you hand it in.
- Plain words and short sentences, as in `problems/AUTHORING.md` (Voice). The Vietnamese is natural Vietnamese with the terms the problems use ("tổ hợp", "phần tử", "hàng", "cột", "điểm rơi", "gốc toạ độ", "điểm ảnh", "mask", "ngưỡng", "biểu đồ tần suất (histogram)"), not a word-for-word copy.

## Hints

`HINTS` holds one to three, opened one by one before the answer. **A hint lets one idea show, in a few words** (the owner, 2026-12-24): a keyword, a name, half a question, with no lead-in and no explanation ("The union is as large as which box?", "Which axis did `None` make?"). It may read vague, as long as the learner pictures something and ties it to the solution: they still have to do the thinking. The first names the idea, usually in 4 to 10 words; the next the obstacle that is left. The second may say a little more: whoever opens it found the question hard enough that the first was not enough. It is still an idea, not a step told in a sentence. None gives the answer, and one hint is enough where there is one idea. Each one opened makes a right answer count for less.

## The summary of a skill

`shorts/<skill>/_summary.py` is what "See why" opens after the answer, in the panel beside the page, next to links to the problems the learner solved. It is a concept (`concepts/README.md`), so it has a `TITLE`, other names in `ALSO` for the search, and a statement can link it by the skill's id. A skill that already has a concept of its name in `concepts/`, such as `histograms-and-tone-curves`, gets no `_summary.py`: "See why" opens that one, and one id has one text. It is a summary for somebody who learnt this once: read one time, it comes back. So a few lines, no lesson: what the thing is, the one or two formulas or rules, the trap. Under the text goes something to play with where seeing it move says more than the lines do (the owner, 2026-12-18): a `draw.Widget` with labels in both languages (`web/src/lib/widgets/`; what it computes is in `calc.ts`, with tests). Skills that are a procedure or a count do without. Whoever does not follow it has forgotten the skill altogether, and solves the old problem again.

## A set for one skill

Eight to ten questions, at least three kinds, at most half of them `choice`, most with a `make`, one or two with `ALSO` when there is a neighbouring skill to mix in (not a prerequisite: those are learnt anyway), one with a figure when the skill can be drawn. No two that ask the same thing in other words.

## Who writes them

One agent, one job (the owner, 2026-12-18). Each starts fresh, after the one before it has finished. The session that talks with the owner plans, briefs them and lands the result; it does not do their work:

1. **The author** writes the questions of a skill, with keys, slips, `WHY` and `check`, and puts its model in `COMPOSER` (the page shows it once the question is answered). It leaves `HINTS` out.
2. **The hint writer** gets finished questions. It answers each one first, notes what it had to think of and in which order, and turns that into `HINTS`. It changes nothing else; a question it cannot answer from the text goes back to the author.
3. **The summary writer** writes `_summary.py` from the finished questions of a skill and the problems the learner solved with it: what those questions need, in a few lines, and a widget where seeing it move helps.
4. **The reviewer** answers each question from `ASK` and the options alone, before looking at the key. Then it reads the file, hints and summary included (`REVIEWER`). Where its answer and the key differ, the question is wrong or unclear.
