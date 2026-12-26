---
title: How long a step may be
kind: answer
fields: [early, late]
label_early: "The reach at $t = {{ t0 }}$, as a positive number"
label_late: "The reach at $t = {{ t1 }}$, as a positive number"
---
The parabola's part, $\frac{1}{2}\,x''(t)\,h^2$, is the first thing that a line leaves out, and for a short step it is most of the miss. So it tells you roughly how wrong a step along the line will be, before you take it.

Say that you allow a certain limit, here {% if show.one %}1 grey level{% else %}half a grey level, ${{ show.limit }}${% endif %}. As long as the parabola's part is not larger than that, whether it is positive or negative, you trust the line. The longest step for which this holds is called the **reach** here:

![Not your curve: the line, the parabola, and the reach. At the end of the reach, the two are as far apart as the limit allows.](figure:what_reach_means)

Your pixel is still the same one:

$$
x(t) = {{ show.curve }}
$$

Find the reach at two noise levels: where your step started, and where it ended.

## What to submit

- The reach at $t = {{ t0 }}$, for a step to a lower noise level.
- The reach at $t = {{ t1 }}$, for a step to a lower noise level.

Take the parabola's part for this, not the true miss, and the limit ${{ show.limit }}$. The reach is the length of a step, so type both as positive numbers. A root such as `sqrt(2/3)` is fine. A decimal must be right to four decimal places.

<!-- hints -->
At the end of the reach: which equation for $h^2$?
<!-- /hints -->
