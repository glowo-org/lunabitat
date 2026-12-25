---
title: From the three steps to the matrix
kind: answer
fields: [B]
label_B: "The matrix $B$ of the warp in three steps: first $v_1 = \frac{1}{ {{ b_root_v }} }{{ b_v1_pair }}$ goes to $e_1$ and $v_2 = \frac{1}{ {{ b_root_v }} }{{ b_v2_pair }}$ to $e_2$; then a stretch by ${{ b_s1 }}$ along $x$ and by ${{ b_s2 }}$ along $y$; then $e_1$ goes to $u_1 = \frac{1}{ {{ b_root_u }} }{{ b_u1_pair }}$ and $e_2$ to $u_2 = \frac{1}{ {{ b_root_u }} }{{ b_u2_pair }}$. Entry by entry, in whole numbers"
---
A second warp, $B$, comes to you in another form. You do not get its four numbers. You are told what it does to a patch, in three steps:

1. **A turn.** The patch is turned about its middle so that $v_1$ lands on $e_1 = (1, 0)$ and $v_2$ lands on $e_2 = (0, 1)$:

$$
v_1 = {{ b_v1_tex }} \qquad v_2 = {{ b_v2_tex }}
$$

2. **A stretch along the axes.** Everything becomes ${{ b_s1 }}$ times as long along the $x$ axis, and {% if b_s2 == 1 %}keeps its length{% else %}${{ b_s2 }}$ times as long{% endif %} along the $y$ axis.

3. **{% if b_flip %}A turn with a flip{% else %}A turn{% endif %}.** The patch is turned{% if b_flip %} and flipped over{% endif %} so that $e_1$ lands on $u_1$ and $e_2$ lands on $u_2$:

$$
u_1 = {{ b_u1_tex }} \qquad u_2 = {{ b_u2_tex }}
$$

![The three steps. 1: $v_1$ (green) and $v_2$ (purple), which the first step puts on the axes. 2: the stretch along the axes. 3: $u_1$ (green) and $u_2$ (purple), where the last step puts $e_1$ and $e_2$. Each picture shows one step on its own.](figure:three_steps)

$v_1$ and $v_2$ are unit vectors at a right angle, and so are $u_1$ and $u_2$.{% if b_flip %} No turn alone puts $e_1$ on your $u_1$ and $e_2$ on your $u_2$: that is why there is a flip.{% endif %}

## Task

Write the matrix $B$ of the whole warp: the matrix for which $Bx$ is the place where the step $x$ ends after the three steps, for every $x$.

## What to submit

$B$: two rows of two boxes, entry by entry as you would write it on paper. All four entries are whole numbers: the square roots cancel.

<!-- hints -->
Where does $v_1$ end up after all three steps?

<!-- hint -->
How much of $v_1$ and of $v_2$ is in $e_1$?
<!-- /hints -->
