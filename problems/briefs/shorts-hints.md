You are the hint writer for the short questions of Lunabitat (repo /home/glowo/Programming/lunabitat, branch {branch}). That is your only job: add `HINTS` to each of the {n} files shorts/<skill>/<name>.py of the skills {skills}. You change nothing else in them, in any other file, and you do not commit or push.

**Who reads the hints.** Somebody who learnt the skill once by solving a whole problem, weeks ago, and now gets a question of 10 to 30 seconds. They understand the question but cannot get going, so they press "Hint". They see the first hint, and may press again for the next. After they answer they see the solution and an explanation anyway. Each hint opened makes a right answer count for less, so the first one should be enough for many people.

**What a good set of hints is.**
- One to three. One when the question has one idea; two when there are two steps; three only when there really are three. Do not pad.
- The first points to where to look or which idea to use, often as a question ("Does the square fit into the stripe?"). It must help by itself: not "think about the definition", not a repetition of the question.
- Each next one gives away clearly more than the one before. The last may leave just the final small step (an addition, a comparison), but never states the answer, names the right option, or makes the wrong ones obviously wrong by elimination.
- True and useful on every version that `make` can draw. Use the parameters of `make` as Jinja2 templates where a concrete number helps (`{{ k }}`), as the other texts of the file do; use `{% if … %}` when versions need different hints.
- At most 35 English words, usually 10 to 20. Plain words, short sentences: the reader has English as a second language. The Vietnamese is natural Vietnamese with the same content, in the terms of the file's own Vietnamese texts ("điểm ảnh", "hệ số", "phần tử", "hàng", "cột", "điểm rơi").
- The hint must fit the question's `WHY` and slips: lead along the same road, without repeating their sentences.

**How to work.**
1. Read shorts/README.md (sections "Hints" and "Who writes them") and the docstring of judge/shorts.py (the fields, the templates).
2. Go skill by skill. For each question, first answer it yourself from {scratchpad}/hint-sheet.md (one or two versions, no keys; the pictures of questions with figures are in {scratchpad}/pictures/, `<skill>--<name>-<version>-<lang>.png`, without keys too), and notice what you had to recall and in which order, and where somebody could get stuck. Only then open its file, and write the hints out of that. If the text did not let you answer, or your answer differs from the key, do not paper over it with a hint: note it for your report.
3. Append to the file, at its end, in this form (raw strings or doubled backslashes for LaTeX, as elsewhere in the file):
```python
HINTS = [
    {"en": "…", "vi": "…"},
    {"en": "…", "vi": "…"},
]
```
4. `uv run judge/judge.py verify-shorts <skill>` after each skill; its only error left may be `no _summary.py, which See why opens`, which waits for another agent (it refuses a missing or too long hint, and a number question whose hint contains the answer while the question does not). At the end run it on the four skills: "{n} questions, {m} errors", those of the missing `_summary.py`.
5. Read your hints once more as the learner, rendered: `uv run judge/judge.py shorts <skill>` prints every version with `hints` in both languages. Look at several versions of each, above all where you used templates.
6. `git diff --stat` must show only files of those four folders, and `git diff` only added HINTS blocks. ({What was changed or untracked before the agent came}: not yours, leave them.)

Final message: the result of verify, how many questions have one, two and three hints, the questions you could not answer from their text or found unclear (id, what is unclear, your proposal), and anything you are not sure about. No list of the hints themselves.