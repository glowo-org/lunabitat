---
title: Sure and wrong
kind: answer
fields: [sq, lg]
label_sq: "The slope of the squared error with respect to $z$, at $z = {{ show.z3 }}$"
label_lg: "The slope of the log-loss with respect to $z$, at $z = {{ show.z3 }}$"
---
{% if show.bird -%}
This photo shows a bird, and the network gives it the score $z = {{ show.z3 }}$. So the network is almost sure that there is no bird, and it is wrong.

What should such an answer cost? Two losses are common. For a photo with a bird they are
{%- else -%}
There is no bird in this photo, and the network gives it the score $z = {{ show.z3 }}$. So the network is almost sure that there is a bird, and it is wrong.

What should such an answer cost? Two losses are common. For a photo without a bird they are
{%- endif %}

$$
\text{squared error} = {% if show.bird %}(1 - p)^2{% else %}p^2{% endif %} \qquad\qquad \text{log-loss} = {% if show.bird %}-\ln p{% else %}-\ln(1 - p){% endif %}
$$

![The two losses for a photo {% if show.bird %}with{% else %}without{% endif %} a bird. Both are 0 when $p$ is {% if show.bird %}1{% else %}0{% endif %}, and both grow when $p$ moves away from it.](figure:two_losses)

Training pushes the score to where the loss is smaller. The slope of the loss with respect to $z$ says how hard: with a slope near 0, the score hardly moves.

One more slope is new here: the slope of $\ln u$ with respect to $u$ is $\frac{1}{u}$.

## What to submit

- The slope of the squared error with respect to $z$.
- The slope of the log-loss with respect to $z$.

Give both with their signs, for your photo at $z = {{ show.z3 }}$.

<!-- hints -->
You know how $z$ moves $p$.

<!-- hint -->
$1 - p$ has a slope of its own.
<!-- /hints -->
