---
title: Two frames
kind: answer
fields: [gap, direction, plane]
label_gap: "For the frame that no plane fits: its third disparity minus the third disparity that a plane would need, given its first two"
label_direction: "A basis of the null space of $S = {{ S | tex }}$: each vector on a row of its own, three entries"
label_plane: "For the frame that a plane fits: the plane that also gives the pixel $({{ Q | join(', ') }})$ the disparity ${{ dq }}$, with $u$ in the top box, $v$ in the middle, $h$ in the bottom"
up_to_direction: span
---
The camera keeps looking at the same three pixels, $p_1 = ({{ pix[0] | join(', ') }})$, $p_2 = ({{ pix[1] | join(', ') }})$ and $p_3 = ({{ pix[2] | join(', ') }})$, so the matrix is still

$$
S = {{ S | tex }}
$$

and its elimination is on your paper: the multipliers were ${{ show.l21 }}$, ${{ show.l31 }}$ and ${{ show.l32 }}$.

## Two frames

In two later frames the matcher gives all three disparities:

$$
\text{frame A:} \quad b_A = {{ da | tex }} \qquad\qquad \text{frame B:} \quad b_B = {{ db | tex }}
$$

In one of the two frames, the three pixels look at one flat surface, and $Sq = b$ has solutions. In the other frame they look across an edge, such as the rim of a table, and no plane $d = u\,x + v\,y + h$ fits the three samples. The page does not say which frame is which.

## All the solutions at once

Suppose that $q_0$ is a solution, $S q_0 = b$, and that $n$ is in the null space of $S$. Then

$$
S\,(q_0 + n) = S q_0 + S n = b + 0 = b
$$

so $q_0 + n$ is a solution as well. And there are no others: if $q_1$ is any solution, then $S\,(q_1 - q_0) = b - b = 0$, so $q_1$ is $q_0$ plus a vector of the null space. In short,

$$
\text{all the solutions of } Sq = b \;=\; \text{one solution} \;+\; \text{the null space of } S
$$

The one solution can be any solution you have found. The null space belongs to $S$ alone: the right-hand side has no say in it.

## A fourth sample

In the frame that a plane fits, the matcher gives one more sample: the pixel $Q = ({{ Q | join(', ') }})$ has disparity ${{ dq }}$. Of all the planes through the three samples of that frame, one passes through this fourth sample too.

![The four pixels in the image, $y$ down: $p_1$, $p_2$ and $p_3$, and $Q$.](figure:four_samples)

## Task

1. For the frame that no plane fits, say by how much it fails. Its first two disparities fix what the third one would have to be, just as they fixed $k$ in checkpoint 3. The **gap** is the third disparity as measured, minus that value.
2. Find a basis of the null space of $S$.
3. For the frame that a plane fits, find the plane through all four samples.

## What to submit

- The gap of the first question. It has a sign.
- The basis of the second: each vector on a row of its own, its three entries separated by spaces. Any basis passes.
- The plane of the third: $u$ in the top box, $v$ in the middle, $h$ in the bottom.

## Note

Take a right-hand side through the three row operations of checkpoint 3, without exchanging or rescaling a row. The gap is what its last row is left with: $0 = \text{gap}$.
