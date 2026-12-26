You review five new **concepts** of Lunabitat (repo `/home/glowo/Programming/lunabitat`, branch `{branch}`), a practice judge that leads from the foundations to computer vision, reinforcement learning for large models, and generative modeling: `concepts/derivative-as-slope.py`, `differentiation-rules.py`, `exponentials-and-sigmoid.py`, `conditional-probability.py`, `bayes-rule.py`. Their writer has finished phase 1 (English and the figures; the `"vi"` texts are copies until phase 2). **Edit nothing**; report findings, which the writer applies before translating into Vietnamese.

Read `concepts/README.md` first, then what the writer was asked, `{batch}/1-concepts.md`, and the writer's report, `{batch}/report-concepts.md`.

They will be linked by eight problems, most of them being composed right now; their plans are in `{ideas}`. Each concept is taught by one problem, where it is shut until that problem is solved, and assumed by those after it. The two finished ones are `problems/contrast-is-a-slope/` and `problems/one-token-at-a-time/`: read their pages. Do not open the folders of the others: they are not finished.

How to look: the dev server runs at http://localhost:5173 (do not start, stop or restart it). `HEIGHT=1560 bash problems/briefs/tools/concept-shot.sh <id>` writes a concept at the panel's width as a PNG and prints its path; Read it, and take away the folder `problems/briefs/tools/shots/` when you are done, which your runs create. The writer's pictures are in `{scratchpad}/concepts/`. `uv run judge/judge.py concept <id>` prints one, `uv run judge/judge.py verify-concepts` checks them all.

Read each first as somebody who learnt it at school and forgot it, and came from a page of a problem that leans on it: after the first sentence, do they know what it is? After the whole, can they go on? Try it: the slope of $x\sqrt{x + 1}$ at 3 by the text of `differentiation-rules` alone; the score that gives the probability 0.8, and the slope there, by `exponentials-and-sigmoid`; two small stories of your own by `conditional-probability` and `bayes-rule`, one of them with three causes.

Then judge:
- **Concepts**: true (work every example out yourself); general, with no trace of one problem; the first sentence enough for a reminder; at most 150 words, within the panel's width; links where they help. Against the bank: search for each by the words people use for it (`uv run judge/judge.py concept-catalog <word> "<a phrase>" …`).
- **Left out on purpose** (the prompt says what, and why): does anything here give the lesson of a problem away? The writer names two doubts: $\sigma(-z) = 1 - \sigma(z)$ with the curve going flat, against *Sure and Wrong*; and the figure of `bayes-rule`, against the page after the first checkpoint of *What a Flag Is Worth*. Settle both.
- **What the later problems lean on**: is a sentence missing that two of them need? Is one there that none needs?
- **Figures**: true to their numbers, readable, about the concept; captions short.
- **Language**: plain English, no idioms; nothing vague or said twice.

Report per file: Blocking / Should fix / Nits, each with the line and a concrete replacement; what already passes, in a line. Download nothing; never open or print `web/.env`; delete nothing you did not create; stop only processes you started. Do the work yourself, without starting other agents.
