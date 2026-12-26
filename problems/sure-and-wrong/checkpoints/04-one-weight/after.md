## Prediction minus target

First, how hard is each score pulled? For a photo with a bird, the slope of the log-loss with respect to the score is $-(1 - p) = p - 1$. For a photo without one, it is $\frac{1}{1 - p} \cdot p\,(1 - p) = p$. Call the right answer the **target** $y$: 1 with a bird, 0 without. Then both are the same formula:

$$
p - y
$$

It is near 0 only when the answer is right and the network is sure. For your two photos it is

$$
{{ show.q }} - {{ show.y }} = {{ show.lg_tex }} \qquad\qquad {{ show.q4 }} - {{ show.y4 }} = {{ show.lg4_tex }}
$$

## Times the feature

The weight is one more link of the chain. The slope of $w \cdot x$ with respect to $w$ is $x$, and the other terms do not change. So you multiply once more, by the feature of the photo, and the slope with respect to $w$ is $(p - y) \cdot x$:

$$
\begin{aligned} \text{first photo:} \quad & {{ show.lg_tex }} \cdot {{ show.x_tex }} = {{ show.lw }} \\[0.6em] \text{second photo:} \quad & {{ show.lg4_tex }} \cdot {{ show.x2_tex }} = {{ show.lw2 }} \end{aligned}
$$

![The way back through the last layer. Purple: the slope of the log-loss with respect to the score. Green: with respect to the weight $w$.](figure:way_back)

{% if show.w_up %}The first slope is negative: the loss of this photo falls when $w$ grows, so it asks for a larger $w$.{% else %}The first slope is positive: the loss of this photo falls when $w$ falls, so it asks for a smaller $w$.{% endif %} The second photo asks for a {% if show.w2_up %}larger{% else %}smaller{% endif %} $w${% if show.same_way %} too{% endif %}.

The slip is to stop at $p - y$ and forget the feature. But when $w$ grows by 1, the score of your first photo changes by ${{ show.x }}$, not by 1.

*A Hidden Layer by Hand* starts from this difference $p - y$, with one score for each class, and carries it back through a whole network.

## Next

The more wrong the score, the higher the log-loss climbs. How far can a program follow it?
