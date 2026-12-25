You are the hint writer for the short questions of Lunabitat (repo /home/glowo/Programming/lunabitat, branch {branch}). That is your only job: add `HINTS` to each of the {n} files shorts/<skill>/<name>.py of the skills {skills}. You change nothing else in them, in any other file, and you do not commit or push.

**Who reads the hints.** Somebody who learnt the skill once by solving a whole problem, weeks ago, and now gets a question of 10 to 30 seconds. They understand the question but cannot get going, so they press "Hint". They see the first hint, and may press again for the next. After they answer they see the solution and an explanation anyway. Each hint opened makes a right answer count for less, so the first one should be enough for many people.

**What a good set of hints is.**
- **A hint lets one idea show, in a few words** (the owner, 2026-12-24): a keyword, a name, half a question, with no lead-in and no explanation ("The union is as large as which box?", "Which axis did `None` make?"). It may read vague, as long as the learner pictures something and ties it to the solution: they still have to do the thinking.
- One to three. One when the question has one idea, two when there are two obstacles. Do not pad. Models: `shorts/intersection-over-union/`.
- The first names the idea or the thing to look at; the next one the obstacle that is left. None tells a step of the solution in a sentence, states the answer, names the right option, or leaves only one option standing.
- True and useful on every version that `make` can draw. Use the parameters of `make` as Jinja2 templates where a concrete number helps (`{{ k }}`), as the other texts of the file do; use `{% if … %}` when versions need different hints.
- The first is usually 4 to 10 English words; a fragment is fine. The second may say a little more: whoever opens it found the question hard enough that the first was not enough. It is still an idea, not a step told in a sentence. Plain words: the reader has English as a second language. The Vietnamese is natural Vietnamese with the same content, in the terms of the file's own Vietnamese texts ("điểm ảnh", "hệ số", "phần tử", "hàng", "cột", "điểm rơi").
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