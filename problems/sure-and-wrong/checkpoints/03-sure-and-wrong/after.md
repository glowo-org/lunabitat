## The logarithm cancels the flat part

At your score, $p = {{ show.q }}$. The loss depends on $p$, and $p$ depends on $z$. So each slope is a product: the slope of the loss with respect to $p$, times the slope of the sigmoid, $p\,(1 - p)$.

$$
\begin{aligned} \text{squared error:} \quad & {% if show.bird %}-2(1 - p) \cdot p\,(1 - p){% else %}2p \cdot p\,(1 - p){% endif %} = {{ show.sq }} \\[0.9em] \text{log-loss:} \quad & {% if show.bird %}-\frac{1}{p} \cdot p\,(1 - p) = -(1 - p){% else %}\frac{1}{1 - p} \cdot p\,(1 - p) = p{% endif %} = {{ show.lg }} \end{aligned}
$$

{% if show.bird -%}
The minus in $-2(1 - p)$ comes from the inside of the square: $1 - p$ has the slope $-1$. Both slopes are negative, so both losses fall when the score grows: training raises the score.
{%- else -%}
In $-\ln(1 - p)$, the inside $1 - p$ has the slope $-1$, and the two minus signs cancel. Both slopes are positive, so both losses fall when the score falls: training lowers the score.
{%- endif %}

The network is sure, so you are on a flat part of the sigmoid: {% if show.bird %}$p${% else %}$1 - p${% endif %} is small, and it is a factor of the slope. In the squared error this small factor stays, and hardly anything gets through. In the log-loss, the logarithm brings the factor {% if show.bird %}$\frac{1}{p}${% else %}$\frac{1}{1 - p}${% endif %}, which is large for the same reason. The two cancel.

![Both losses over the score. The arrow{% if show.arrow %}s show{% else %} shows{% endif %} how hard {% if show.arrow %}each loss{% else %}the log-loss{% endif %} pulls your score towards the right answer.{% if not show.arrow %} The pull of the squared error is too small for an arrow: only its number is written.{% endif %} Far out on the wrong side, the squared error is flat, and the log-loss is almost a straight line.](figure:over_the_score)

So the log-loss pulls your photo about {{ show.factor }} times as hard as the squared error does.

The slip is to stop at the slope with respect to $p$. For the squared error that is {% if show.bird %}$-2(1 - p)${% else %}$2p${% endif %}, and it looks large. But training acts on the score, and $p$ follows only through the flat sigmoid.

## Next

Training cannot move the score directly either. It changes the **weights** of the network. What does the loss do to one weight?
