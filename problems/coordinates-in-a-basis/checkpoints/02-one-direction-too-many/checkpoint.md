---
title: One direction too many
kind: answer
fields: [dep, recipe]
label_dep: "The numbers $\alpha$ and $\beta$ with $b_3 = \alpha\,b_1 + \beta\,b_2$, for $b_1 = {{ b1 | tex }}$, $b_2 = {{ b2 | tex }}$ and $b_3 = {{ b3 | tex }}$: $\alpha$ in the top box, $\beta$ in the bottom box"
label_recipe: "The recipe $(r_1, r_2, r_3)$ with $q - o = r_1\,b_1 + r_2\,b_2 + r_3\,b_3$ and $r_3 = {{ t }}$, for $o = ({{ o | join(', ') }})$ and $q = ({{ q | join(', ') }})$: $r_1$ in the top box, $r_2$ in the middle, $r_3$ in the bottom box"
---
Nothing stops you from naming a third step. Say a second pattern on the board, or a detector, gives you one more arrow, $b_3$. See what it does to the addresses.

On the example board of checkpoint 1, take this third step:

$$
b_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix} \qquad b_2 = \begin{bmatrix} -2 \\ 2 \end{bmatrix} \qquad b_3 = \begin{bmatrix} -2 \\ 5 \end{bmatrix}
$$

## A walk that goes nowhere

Look at the picture. One step along $b_1$ and two steps along $b_2$ lead to the same corner as one step along $b_3$.

![The example board. One step along $b_1$, two steps along $b_2$, then one step backwards along $b_3$: the walk is back at $o$.](figure:example_loop)

In a formula:

$$
b_3 = b_1 + 2\,b_2 \qquad \text{or} \qquad b_1 + 2\,b_2 - b_3 = 0
$$

The second form is a walk that ends where it started: a loop. Vectors that allow such a loop are called **linearly dependent**. In words: some combination of them gives the zero vector, and not all of its coefficients are 0.

If the only combination that gives the zero vector is the one with all coefficients 0, the vectors are **linearly independent**. Then none of them is a combination of the others. Two vectors that do not lie on one line are independent.

In the plane, three vectors are always dependent. Here is why: $b_1$ and $b_2$ are a basis, so they reach every vector of the plane, and $b_3$ is one of them.

## What a loop does to an address

In checkpoint 1 the example pixel $q = (17, 10)$ had the coordinates $(2, -\tfrac{1}{2})$:

$$
q - o = 2\,b_1 - \tfrac{1}{2}\,b_2
$$

Now ask for a walk to the same pixel that takes one step along $b_3$. That step is the same as $b_1 + 2\,b_2$, so take that much away from the old walk:

$$
q - o = (2 - 1)\,b_1 + \left(-\tfrac{1}{2} - 2\right) b_2 + 1\,b_3 = b_1 - \tfrac{5}{2}\,b_2 + b_3
$$

Check it: $(2, 1) - \tfrac{5}{2}\,(-2, 2) + (-2, 5) = (5, 1)$, and that is $q - o$.

So the pixel has a second recipe, $(1, -\tfrac{5}{2}, 1)$, next to the first, $(2, -\tfrac{1}{2}, 0)$. Each number of steps along $b_3$ gives another one. With three steps in the plane, a pixel no longer has one address.

## Task

Your board of checkpoint 1, with a third step:

$$
o = ({{ o | join(', ') }}) \qquad b_1 = {{ b1 | tex }} \qquad b_2 = {{ b2 | tex }} \qquad b_3 = {{ b3 | tex }}
$$

The pixel is again $q = ({{ q | join(', ') }})$. In checkpoint 1 you found its coordinates in the basis $b_1$, $b_2$: $c = ({{ k1.c | join(', ') }})$.

![Your board with its three steps, and the pixel $q$.](figure:your_three)

1. Write the third step with the first two: find $\alpha$ and $\beta$ with $b_3 = \alpha\,b_1 + \beta\,b_2$.
2. Find the recipe for $q$ that takes exactly {{ t | abs }} {{ 'step' if t | abs == 1 else 'steps' }} {{ 'backwards ' if t < 0 else '' }}along $b_3$: the numbers $r_1$ and $r_2$ with $q - o = r_1\,b_1 + r_2\,b_2 {{ k2.t_term }}$.{% if t < 0 %} A step backwards counts as $-1$, so $r_3 = {{ t }}$.{% endif %}

## What to submit

- $\alpha$ in the top box and $\beta$ in the bottom box.
- The recipe: $r_1$ in the top box, $r_2$ in the middle and $r_3 = {{ t }}$ in the bottom box. Type $r_3$ too, although it is given.

Type a fraction as it is, for example `7/3`.
