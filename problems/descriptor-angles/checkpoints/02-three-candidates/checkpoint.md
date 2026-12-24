---
title: Three candidates
kind: answer
fields: [angle, c3_value, near_dist, best_cos]
label_angle: "The angle between $q$ and $c_1$, in degrees"
label_c3_value: "{% if given == 'distance' %}The dot product $q \cdot c_3${% else %}The Euclidean distance $\lVert q - c_3 \rVert${% endif %}"
label_near_dist: "The Euclidean distance from $q$ to its nearest candidate by distance"
label_best_cos: "The cosine similarity of $q$ and its nearest candidate by cosine"
---
The matcher now has three candidates for the query $q = ({{ q | join(", ") }})$:

- $c_1 = ({{ c1 | join(", ") }})$, the one you have measured;
- $c_2 = ({{ c2 | join(", ") }})$;
- $c_3$, whose entries are hidden. You know only its length, ${\lVert c_3 \rVert = {{ c3_norm }} }$, and {% if given == "distance" %}its distance to the query, ${\lVert q - c_3 \rVert = {{ c3_dist }} }${% else %}its dot product with the query, ${q \cdot c_3 = {{ c3_dot }} }${% endif %}.

{% if n == 3 %}
![Your $q$, $c_1$ and $c_2$ as arrows in space, each tip joined to the floor by a dashed line. $c_3$ is not drawn.](figure:your_candidates)
{% else %}
![Your $q$, $c_1$ and $c_2$ as bars, three bars for each entry. $c_3$ is not drawn.](figure:your_candidates)
{% endif %}

The nearest candidate **by distance** has the smallest distance to $q$. The nearest **by cosine** has the largest cosine similarity to $q$, so the smallest angle. No two candidates tie, in either measure.

## What to submit

1. The angle between $q$ and $c_1$ in degrees, from $0^\circ$ to $180^\circ$, never negative.
2. {% if given == "distance" %}The dot product $q \cdot c_3$.{% else %}The distance $\lVert q - c_3 \rVert$.{% endif %}
3. The distance from $q$ to its nearest candidate by distance.
4. The cosine similarity of $q$ and its nearest candidate by cosine.

Each has an exact form.

<!-- hints -->
$\lVert q - c_3 \rVert^2$ as a dot product?

<!-- hint -->
Open the brackets: which pieces do you already know?
<!-- /hints -->
