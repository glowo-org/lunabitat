## The score moves evenly, the probability does not

First the slope with respect to the score. With the log-loss, it is prediction minus target. The right answer is "{{ answer }}", so the target is {{ three.target }}. Then multiply by the feature, because $z$ changes by $x$ for each 1 of $w$:

$$
\left({{ three.p }} - {{ three.target }}\right) \cdot {{ three.x }} = {{ three.pull }} \cdot {{ three.x }} {{ three.dL }}
$$

For the turn, go back from the probability to the score. The odds $\frac{p}{1 - p}$ are $e^z$. They must go from ${{ three.before }}$ to ${{ three.after }}$, {% if three.more %}which is ${{ three.times }}$ times as much{% else %}which is only ${{ three.times }}$ of that{% endif %}. So the score must change by $\ln {{ three.times }}$, and it changes by $x$ for each 1 of $w$:

$$
\text{turn} = \frac{\ln {{ three.times }} }{ {{- x -}} } \approx {{ three.dw }}
$$

![The probability of your example over the turn of $w$. Green: your turn. Red: the turn of the slip, which does not reach the goal.](figure:along_the_turn)

{% if three.up -%}
The slope is negative and the turn is positive: a larger $w$ makes this loss smaller.
{%- else -%}
The slope is positive and the turn is negative: a smaller $w$ makes this loss smaller.
{%- endif %}

The slip here is to divide the change of the probability by the feature: $\left({{ three.q }} - {{ three.p }}\right) / {{ three.x }} {{ three.slip }}$. But $w$ moves the score, and the probability only follows it along the sigmoid.

If this checkpoint was harder than it should be, the practice problem for it is *Sure and Wrong*.

## Next

One example must not decide alone. What is the best $w$ for all of them?
