## Against the slope

![Left: the change of $w$ (orange) and of the loss (purple) between the two neighbours. Right: the line with this slope through the middle, and your turn (green).](figure:slope_and_turn)

From $w = {{ one.ws[0] }}$ to $w = {{ one.ws[2] }}$, the weight grows by ${{ one.run }}$, and the loss changes by ${{ one.rise }}$:

$$
\text{slope} = \frac{ {{- one.losses[2] }} - {{ one.losses[0] -}} }{ {{- one.ws[2] }} - {{ one.first -}} } = \frac{ {{- one.rise -}} }{ {{- one.run -}} } = {{ one.slope }}
$$

A small turn, times the slope, is the change of the loss. You want the change $-{{ fall }}$, so divide:

$$
\text{turn} = \frac{-{{ fall }} }{ {{- one.slope -}} } = {{ one.dw }}
$$

{% if one.climbs -%}
The slope is positive: the loss climbs when $w$ grows, so you have to turn $w$ down.
{%- else -%}
The slope is negative: the loss falls when $w$ grows, so you have to turn $w$ up.
{%- endif %} Training turns every weight of a network in this way, against its slope.

The slip here is to divide ${{ fall }}$ by the slope and to forget its minus. That turns $w$ the wrong way, and along the line the loss grows by ${{ fall }}$.

If this checkpoint was harder than it should be, the practice problem for it is *Contrast Is a Slope*.

## Next

The same weight, and what it does to a score.
