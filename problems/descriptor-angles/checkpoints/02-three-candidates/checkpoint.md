---
title: Three candidates
kind: answer
fields: [angle, c3_value, near_dist, best_cos]
label_angle: "The angle between $q$ and $c_1$, in degrees"
label_c3_value: "{% if given == 'distance' %}The dot product $q \cdot c_3${% else %}The Euclidean distance $\lVert q - c_3 \rVert${% endif %}"
label_near_dist: "The Euclidean distance from $q$ to its nearest candidate by distance"
label_best_cos: "The cosine similarity of $q$ and its nearest candidate by cosine"
---
The matcher's index answers the query $q = ({{ q | join(", ") }})$ with three candidates:

- $c_1 = ({{ c1 | join(", ") }})$, the one you have measured;
- $c_2 = ({{ c2 | join(", ") }})$;
- $c_3$. The index keeps its entries to itself. It reports only two numbers about it: its length $\lVert c_3 \rVert = {{ c3_norm }}$, and {% if given == "distance" %}its distance to the query, $\lVert q - c_3 \rVert = {{ c3_dist }}${% else %}its dot product with the query, $q \cdot c_3 = {{ c3_dot }}${% endif %}.

{% if n == 3 %}
![Your $q$, $c_1$ and $c_2$ as arrows in space ($x$, $y$, $z$: the first, second and third entry), each tip joined to the floor by a dashed line. There is no arrow for $c_3$: you know only two numbers about it.](figure:your_candidates)
{% else %}
![Your $q$, $c_1$ and $c_2$ as bars, three bars for each entry. There are no bars for $c_3$: you know only two numbers about it.](figure:your_candidates)
{% endif %}

## What to find

1. **The angle** $\theta$ between $q$ and $c_1$, in degrees, with $0^\circ \le \theta \le 180^\circ$. You found its cosine in checkpoint 1. Now go back from the cosine to the angle.
2. {% if given == "distance" %}**The dot product** $q \cdot c_3$.{% else %}**The Euclidean distance** $\lVert q - c_3 \rVert$.{% endif %} The two numbers the index reports are enough. Write the squared distance as a dot product, $\lVert q - c_3 \rVert^2 = (q - c_3) \cdot (q - c_3)$, and multiply it out.
3. **The nearest candidate by distance**: the $c_i$ with the smallest distance $\lVert q - c_i \rVert$. Give that distance.
4. **The nearest candidate by cosine**: the $c_i$ with the largest cosine similarity to $q$. It is the one at the smallest angle from $q$. Give that cosine similarity.

## What to submit

The angle in degrees (not radians), {% if given == "distance" %}the dot product $q \cdot c_3${% else %}the distance $\lVert q - c_3 \rVert${% endif %}, the smallest distance and the largest cosine similarity, each in an exact form. No two candidates tie, in either measure.
