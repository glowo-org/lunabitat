---
title: What the method remembers
kind: answer
fields: [T, y]
label_T: "The matrix $T$ with $A = QT$, for $A = {{ k2.A | tex }}$ and $Q = {{ k2.Q | tex }}$: two rows of two boxes, entry by entry as you would write it on paper"
label_y: "The coordinates $y$ of $b = {{ k3.recipe }} = {{ k3.b | tex }}$ in the frame $q_1$, $q_2$, so that $b = y_1\,q_1 + y_2\,q_2$: $y_1$ in the top box, $y_2$ in the bottom box"
---
Gram–Schmidt went from $a_1$ and $a_2$ to $q_1$ and $q_2$. Now go the other way: how are $a_1$ and $a_2$ made from $q_1$ and $q_2$?

Read the moves backwards. Move 1 says that $a_1$ is $q_1$ times a number. Moves 2 and 3 say that $a_2$ is $q_1$ times a number, plus $q_2$ times a number.

## One matrix for both recipes

Put $a_1$ and $a_2$ into the columns of a matrix $A$, and $q_1$ and $q_2$ into the columns of a matrix $Q$. Then one product holds both recipes:

$$
A = QT
$$

$Q$ times the first column of $T$ is $a_1$, and $Q$ times the second column of $T$ is $a_2$. $T$ has two rows and two columns, and one of its four entries is 0.

![Your $A$, and the $Q$ that you found: the first two columns of your rotation. $T$ is for you to fill.](figure:factor_cells)

## A vector made from your arrows

$$
b = {{ k3.recipe }} = {{ k3.b | tex }}
$$

$b$ lies in the plane of $a_1$ and $a_2$, so it has coordinates in the frame: two numbers $y_1$ and $y_2$ with

$$
b = y_1\,q_1 + y_2\,q_2
$$

There is a long way to these two numbers and a short one. Both give the same $y$.

## What to submit

- $T$: two rows of two boxes, entry by entry as you would write it on paper.
- $y$: $y_1$ in the top box, $y_2$ in the bottom box.

Both must be exact. Before you send $T$, multiply: $QT$ must give your $A$ back.

<!-- hints -->
Move 2, backwards: what did $a_2$ lose?

<!-- hint -->
For $y$: $b$ is made of $a_1$ and $a_2$. And what are those made of?
<!-- /hints -->
