---
title: Some frames ahead
kind: answer
fields: [c, xn, rest]
label_c: "The coordinates $c$ of $x_0 = ({{ track.x0 | join(', ') }})$ in the basis of the eigenvectors of $F = {{ tr.F | tex }}$, each eigenvector scaled so that its first entry is 1: $c_1$, for the eigenvector of the larger eigenvalue, in the top box, and $c_2$ in the bottom box"
label_xn: "The state $x_{ {{ tr.n }} } = F^{ {{ tr.n }} } x_0$: the position in the top box, the velocity in the bottom box; an entry may be an expression, such as 5*(3/7)^4"
label_rest: "The state at rest, which $F^n x_0$ comes closer and closer to as $n$ grows: the position in the top box, the velocity in the bottom box"
---
A tracker follows an object that moves along a row of the image. It keeps the **state** of the object as a column of two numbers: on top its position $p$, in pixels, and below its velocity $w$, in pixels per frame.

When the detector loses the object, the tracker **coasts**: it predicts each frame from the frame before. The position moves on by the velocity. The tracker trusts the old velocity less and less: every frame multiplies it by a number $d$ between 0 and 1:

$$
\begin{bmatrix} p \\ w \end{bmatrix} \ \longmapsto\ \begin{bmatrix} p + w \\ d\,w \end{bmatrix} = F \begin{bmatrix} p \\ w \end{bmatrix} \qquad F = \begin{bmatrix} 1 & 1 \\ 0 & d \end{bmatrix}
$$

A Kalman filter predicts its state in the same way.

## Your tracker

$$
F = {{ tr.F | tex }} \qquad x_0 = {{ track.x0 | tex }}
$$

The detector loses the object at frame 0, in the state $x_0$: at position {{ tr.p0 }}, moving to the {{ "left" if tr.left else "right" }} at {{ tr.speed }} {{ "pixel" if tr.speed == 1 else "pixels" }} per frame.

![The row of the image, with the object at frame 0 and the place where the tracker puts it at frame 1.](figure:first_frames)

For the state at frame {{ tr.n }} you could apply $F$ {{ tr.n }} times. In the basis of the eigenvectors of $F$ there is a shorter way.

## Task

1. Find the eigenvalues and the eigenvectors of $F$. Scale each eigenvector so that its first entry is 1. Call the eigenvector of the larger eigenvalue $v_1$ and the other one $v_2$. Then find the coordinates $c$ of $x_0$ in this basis: $x_0 = c_1 v_1 + c_2 v_2$.
2. Find the state $x_{ {{ tr.n }} } = F^{ {{ tr.n }} } x_0$ at frame {{ tr.n }}.
3. As $n$ grows, $F^n x_0$ comes closer and closer to one state: the object at rest. Find that state.

## What to submit

- $c$: $c_1$ in the top box, $c_2$ in the bottom box.
- $x_{ {{ tr.n }} }$: the position in the top box, the velocity in the bottom box. An entry may be an expression, such as `5*(3/7)^4`.
- The state at rest: the position in the top box, the velocity in the bottom box.

All three must be exact.

<!-- hints -->
What does $F$ do to $v_1$? And to $v_2$?
<!-- /hints -->
