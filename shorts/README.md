# Short questions

Questions that take 10 to 30 seconds (F-012). They keep a skill alive that the learner got by solving a whole problem: the web picks one by what is about to fade, the learner answers, and the answer updates the memory of that skill (M-009). They do not teach and do not prove mastery; problems and block gates do.

One question is one Python file, `shorts/<skill>/<name>.py`, where `<skill>` is an id from `problems/syllabus/`. `judge/shorts.py` documents every field. The shortest way in is to read `matrix-vector/one-entry.py` (number), `linear-combination/line-or-plane.py` (choice, with words that change with the version), `transforms-2d/which-picture.py` (pictures), `transforms-2d/turn-about-a-point.py` (order), `linear-combination/first-slip.py` (line) and `transforms-2d/keeps-lengths.py` (multi).

```bash
uv run judge/judge.py verify-shorts [skill…]   # the checks; CI runs them on all
uv run judge/judge.py shorts [skill…]          # what the web gets, keys included
```

With the dev server up, `/dev/shorts?skill=<skill>&n=3` shows each question with its key and its slips (`&lang=vi` for Vietnamese, `&v=K` for other versions).

## What makes a good one

- **One idea, one screen.** Read in 5 seconds, answered in 10 to 30, without paper. Arithmetic a person does in the head: small integers, quarters, halves. No scrolling, no chain of steps.
- **It makes the learner recall or decide**, not recognise a phrase. Prefer "what does this do", "which one cannot be", "what went wrong" to "what is the definition of". If it can be answered without the skill (the longest option, the only one with the right shape, the odd sign), rewrite it.
- **Every wrong option is a mistake somebody makes**, and its slip says which: "Those are the rows of $A$. The walk goes along its columns." The wrong answers of the problems that train the skill (`problems/*/checkpoints/*/wrong/wa_*.py`) are a ready list of such mistakes. No filler options, no jokes, no "all of the above".
- **Exactly one key**, whatever the learner assumes. Say what is needed ($y$ up or down, "always", "for any $P$ and $Q$").
- **`WHY` gives the reason in one or two sentences**, so a wrong guess still leaves something. It must hold for every version.
- **Numbers come from `make`**, the key is computed, and `check(p)` gets to it another way (the definition, numpy, brute force over the options). Never type a key by hand where code can work it out.
- **Only what the skill and its prerequisites cover.** A question that needs another skill lists it in `ALSO`, and is then asked only to somebody who has learnt both. These mixed questions are valuable: aim for one or two per skill.
- **Tie it to vision where it comes naturally**: a pixel, a blend, an image that turns on a screen.
- **The key must not stand out** without the skill: not the only even split, not the only option that repeats a number from the question, not the same two options in every version.
- **Say the convention the key rests on** when a careful reader could take another one ("a class missing from both should get IoU 1").
- **Figures**: draw bars with `polygon`, not with thick segments (their round ends cover the labels), and give words `upright=True`, or they are set as maths. If you cannot look at a figure, say so when you hand it in.
- Plain words and short sentences, as in `problems/AUTHORING.md` (Voice). The Vietnamese is natural Vietnamese with the terms the problems use ("tổ hợp", "phần tử", "hàng", "cột", "điểm rơi", "gốc toạ độ", "điểm ảnh", "mask", "ngưỡng", "biểu đồ tần suất (histogram)"), not a word-for-word copy.

## A set for one skill

Eight to ten questions, at least three kinds, at most half of them `choice`, most with a `make`, one or two with `ALSO` when there is a neighbouring skill to mix in (not a prerequisite: those are learnt anyway), one with a figure when the skill can be drawn. No two that ask the same thing in other words.

## Who writes them

The author puts its model in `COMPOSER`. Another model checks them before they land (`REVIEWER`): it answers each question from `ASK` and the options alone, before looking at the key, then reads the file. Where its answer and the key differ, the question is wrong or unclear.
