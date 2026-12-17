---
title: One pair, four numbers
kind: answer
fields: [norm_q, norm_c, dist, cos]
label_norm_q: "The length $\lVert q \rVert$ of the query"
label_norm_c: "The length $\lVert c_1 \rVert$ of the candidate"
label_dist: "The Euclidean distance $\lVert q - c_1 \rVert$ between them"
label_cos: "The cosine similarity of $q$ and $c_1$"
---
A matcher holds a query descriptor $q$, and the first candidate $c_1$ it wants to compare with it:

$$
q = ({{ q | join(", ") }}) \qquad c_1 = ({{ c1 | join(", ") }})
$$

{% if n == 3 %}
![Your $q$ and $c_1$ as arrows in space: $x$ is the first entry, $y$ the second, $z$ the third. A dashed line joins each tip to the floor; the dashed shadow on the floor runs from the origin to the point under the tip.](figure:your_pair)
{% else %}
![Your $q$ and $c_1$ as bars, one pair of bars for each of the four entries. A bar below the line is a negative entry.](figure:your_pair)
{% endif %}

Your job is to measure this pair with four numbers: two lengths, one distance and one cosine similarity.

## The four numbers on a small example

Here are two arrows in the plane, $u = (8, 6)$ and $v = (1, 6)$:

![The two lengths are written beside the arrows, the distance $7$ beside the dashed gap between the tips, and $\theta$ marks the angle between the arrows.](figure:example_pair)

**Length.** The length of $u$ is how long its arrow is. Square the entries, add them, take the square root. This is Pythagoras:

$$
\lVert u \rVert = \sqrt{u \cdot u} = \sqrt{8^2 + 6^2} = 10 \qquad \lVert v \rVert = \sqrt{1^2 + 6^2} = \sqrt{37}
$$

**Distance.** The distance is the gap between the two tips. Subtract entry by entry, then take the length of what is left:

$$
u - v = (7, 0) \qquad \lVert u - v \rVert = 7
$$

**Cosine similarity.** This one looks at the directions only. Take the dot product, then divide it by both lengths:

$$
\frac{u \cdot v}{\lVert u \rVert \, \lVert v \rVert} = \frac{8 \cdot 1 + 6 \cdot 6}{10 \sqrt{37}} = \frac{44}{10\sqrt{37}} \approx 0.72
$$

It is the cosine of the angle $\theta$, so it lies between $-1$ and $1$: it is $1$ when the arrows point the same way, $0$ at a right angle, and $-1$ when they point in opposite directions. It has no unit.

With {{ n }} entries nothing changes: each sum just has {{ n }} terms instead of 2.{% if n == 4 %} On your bars, the dot product multiplies the two bars of each entry and adds the four products.{% endif %}

## What to submit

Four numbers, in this order: the length $\lVert q \rVert$, the length $\lVert c_1 \rVert$, the distance $\lVert q - c_1 \rVert$, and the cosine similarity of $q$ and $c_1$. Each has an exact form with at most one square root in it.

Keep your working ($q \cdot q$, $q \cdot c_1$ and the rest): the next checkpoint goes on with the same two vectors.
