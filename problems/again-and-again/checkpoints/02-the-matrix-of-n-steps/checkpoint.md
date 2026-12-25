---
title: The matrix of n steps
kind: answer
fields: [Sn]
label_Sn: "The matrix $S^{ {{ st.n }} }$ for $S = {{ st.S | tex }}$: entry by entry as you would write it on paper; an entry may be an expression, such as 5*(3/7)^6 + 2/3*(1/9)^6"
---
In checkpoint 1 you followed one state. A program that handles many objects wants more: one matrix that jumps $n$ frames ahead, whatever the state. That matrix is $A^n$, and the eigenvectors give it without $n$ multiplications.

## A camera that steers

A camera on a motor keeps its object in the middle of the frame. Its state is again a column of two numbers: on top the **offset** $e$ of the object from the middle, in pixels, and below the velocity $w$ of that offset, in pixels per frame.

Every frame the offset moves on by the velocity, and the motor pulls the object back towards the middle. The pull is $k$ times the offset, and the old velocity fades by a factor $d$:

$$
\begin{bmatrix} e \\ w \end{bmatrix} \ \longmapsto\ \begin{bmatrix} e + w \\ d\,w - k\,e \end{bmatrix} = S \begin{bmatrix} e \\ w \end{bmatrix} \qquad S = \begin{bmatrix} 1 & 1 \\ -k & d \end{bmatrix}
$$

## Your camera

Your camera has $k = {{ st.k }}$ and $d = {{ st.d }}$:

$$
S = {{ st.S | tex }}
$$

![An object that starts {{ st.start }} pixels to the right of the middle, at rest, and where your camera has it in the next three frames.](figure:steering)

## Task

Find $S^{ {{ st.n }} }$, the matrix that takes the state of your camera at any frame to its state {{ st.n }} frames later.

## What to submit

$S^{ {{ st.n }} }$: two rows of two boxes. Its entries have large denominators, so type them as expressions, such as `5*(3/7)^6 + 2/3*(1/9)^6`. They must be exact.

<!-- hints -->
In the basis of its eigenvectors, what matrix is $S$?

<!-- hint -->
The columns of $S^n$: where do $(1, 0)$ and $(0, 1)$ go?
<!-- /hints -->
