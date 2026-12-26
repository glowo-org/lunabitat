## One leak, two right answers

![Left: all questions. Right: only those that A gets right. The coloured part: B gets them right. B keeps its two scores. Only the shares of leaked and clean questions change.](figure:b_where_a_is_right)

In each group the answers are independent, so there you may multiply. Then add the two paths:

$$
{{ three.a }} \cdot {{ two.on }} \cdot {{ three.h }} + {{ three.not_a }} \cdot {{ two.off }} \cdot {{ three.c }} = {{ four.path_leaked }} + {{ four.path_clean }} = {{ four.both }}
$$

When you know that A is right, only the questions that A gets right are left. They are {{ four.r }} of the test, the score of A on all questions, so divide by it:

$$
P(\text{B right} \mid \text{A right}) = \frac{ {{- four.both -}} }{ {{- four.r -}} } {{ four.second_is }}
$$

On the whole test, the score of B is only {{ four.s }}. A has not helped B. But a question that A gets right is more likely to have leaked: ${{ two.both }} / {{ two.right }} {{ four.leak_is }}$, against {{ three.a }} on the whole test. And on leaked questions B is right more often too. The leak is a **common cause**. So when two models are right on the same questions, this does not show that they think alike: a leak alone can do it.

Real tests are not that simple. A hard question is hard for both models, and models that learned from the same texts often make the same mistakes. So even on clean questions, their answers are usually not independent.

The slip here is to multiply the two scores on the whole test: ${{ four.r }} \cdot {{ four.s }} {{ four.slip_is }}$. That would be right only if the answers were independent over all questions.

If this checkpoint was harder than it should be, the practice problem for it is *When Both Cameras Miss*.

## The block is done

With this gate accepted, the block *Events and conditional probability* is behind you.

You can now find the probability of an event, work it out again when you learn something new, and say when two probabilities may be multiplied. *Robust Line Fitting* comes back to this. It draws a line through two random points, many times, and hopes that at least one pair holds only points that belong to the line. How many times is enough? That is "at least one" from checkpoint 1.

This gate asks for no code. If you skipped *Keep the Worlds That Fit*, try it now: you write one function that answers every question of this kind.

The next block is *Random variables and expectation*. In it, every case also has a number, and you ask for the mean. A score is such a mean already: 1 for each right answer, 0 for each wrong one.
