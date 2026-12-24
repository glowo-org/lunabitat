---
title: One pair, four numbers
kind: answer
fields: [norm_q, norm_c, dist, cos]
label_norm_q: "The length $\lVert q \rVert$ of the query"
label_norm_c: "The length $\lVert c_1 \rVert$ of the candidate"
label_dist: "The Euclidean distance $\lVert q - c_1 \rVert$ between them"
label_cos: "The cosine similarity of $q$ and $c_1$"
---
A matcher compares a query $q$ with a first candidate $c_1$:

$$
q = ({{ q | join(", ") }}) \qquad c_1 = ({{ c1 | join(", ") }})
$$

{% if n == 3 %}
![Your $q$ and $c_1$ as arrows in space: $x$ is the first entry, $y$ the second, $z$ the third. The dashed lines go from each tip straight to the floor, the plane $z = 0$, and from there to the origin.](figure:your_pair)
{% else %}
![Your $q$ and $c_1$ as bars, because arrows with four entries cannot be drawn: one pair of bars for each entry. A bar below the line is a negative entry.](figure:your_pair)
{% endif %}

## Measuring with the dot product

To get the **dot product** of two vectors, multiply their entries in pairs and add the products:

$$
a \cdot b = a_1 b_1 + \dots + a_n b_n
$$

Lengths, distances and angles all come from it. Look at $u = (8, 6)$ and $v = (1, 6)$:

![The two lengths are written beside the arrows, the distance $7$ beside the dashed gap between the tips.](figure:example_pair)

The **length** of a vector is the square root of its dot product with itself:

$$
\lVert u \rVert = \sqrt{u \cdot u} = \sqrt{8^2 + 6^2} = 10 \qquad \lVert v \rVert = \sqrt{1^2 + 6^2} = \sqrt{37}
$$

The **Euclidean distance** is the length of the difference:

$$
u - v = (7, 0) \qquad \lVert u - v \rVert = 7
$$

The **cosine similarity** is the dot product divided by both lengths. It is the cosine of the angle $\theta$ between the arrows, from $0^\circ$ to $180^\circ$:

$$
\cos\theta = \frac{u \cdot v}{\lVert u \rVert \, \lVert v \rVert} = \frac{8 \cdot 1 + 6 \cdot 6}{10 \sqrt{37}} = \frac{44}{10\sqrt{37}} \approx 0.72
$$

## What to submit

Four numbers: the length $\lVert q \rVert$, the length $\lVert c_1 \rVert$, the distance $\lVert q - c_1 \rVert$, and the cosine similarity of $q$ and $c_1$. Each has an exact form with at most one square root in it.

Keep your working: the next checkpoint goes on with the same two vectors.
