---
title: The matrix of a form
kind: answer
fields: [M, E]
label_M: "The symmetric matrix $M$ with $E(d) = d^\top M\, d$, for $E(1, 0) = {{ E10 }}$, $E(0, 1) = {{ E01 }}$ and $E(1, 1) = {{ E11 }}$"
label_E: "The error $E(d)$ that this $M$ gives at the shift $d = ({{ d4 | join(', ') }})$"
---
A function such as $E(d) = d^\top M\, d$ is called a **quadratic form**. It takes a vector and gives one number. *Points as Rows* made a number like this from two points and a matrix, $x'^\top F x$. Here the same vector stands on both sides:

$$
E(d) = \begin{bmatrix} u & v \end{bmatrix} \begin{bmatrix} a & b \\ b & c \end{bmatrix} \begin{bmatrix} u \\ v \end{bmatrix}
$$

The matrix of a form is always taken **symmetric**: the same $b$ in both corners. Then a form has exactly one matrix, and only three numbers decide the whole surface: $a$, $b$ and $c$. So three measurements are enough to find them.

## Your measurements

A tracker shifted its window three times, and measured the matching error each time:

$$
E(1, 0) = {{ E10 }} \qquad E(0, 1) = {{ E01 }} \qquad E(1, 1) = {{ E11 }}
$$

![The plane of shifts, with $v$ pointing down. Each black dot is a shift, with the error measured there; at the origin, no shift and no error. The hollow dot is the shift of the task.](figure:measured)

## Task

1. Find the symmetric matrix $M$ of the form that has these three values.
2. Use it to predict the error at a shift that was not measured: $d = ({{ d4 | join(', ') }})$.

## What to submit

- $M$: two rows of two boxes.
- $E(d)$ at $d = ({{ d4 | join(', ') }})$: one number.

All five are whole numbers and must be exact.
