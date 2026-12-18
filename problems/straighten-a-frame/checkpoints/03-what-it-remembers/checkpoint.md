---
title: What the method remembers
kind: answer
fields: [T, y]
label_T: "The matrix $T$ with $A = QT$, for $A = {{ k2.A | tex }}$ and $Q = {{ k2.Q | tex }}$: two rows of two boxes, entry by entry as you would write it on paper"
label_y: "The coordinates $y$ of $b = {{ k3.recipe }} = {{ k3.b | tex }}$ in the frame $q_1$, $q_2$, so that $b = y_1\,q_1 + y_2\,q_2$: $y_1$ in the top box, $y_2$ in the bottom box"
---
## Back from the frame to the arrows

Gram–Schmidt went from $a_1$ and $a_2$ to $q_1$ and $q_2$. Now go the other way. How are $a_1$ and $a_2$ made from $q_1$ and $q_2$?

Read the moves backwards.

- Move 1 was $q_1 = a_1 / \lVert a_1 \rVert$. So $a_1$ is $q_1$ times a number.
- Move 2 was $u_2 = a_2 - (q_1 \cdot a_2)\,q_1$, and move 3 made $u_2$ a number times $q_2$. So $a_2$ is $q_1$ times a number, plus $q_2$ times a number.

Each of your two arrows has a recipe in the frame. The numbers of the two recipes are the ones that the moves met on the way.

## One matrix for both recipes

Put $a_1$ and $a_2$ into the columns of a matrix $A$, and $q_1$ and $q_2$ into the columns of a matrix $Q$. In *Where the Basis Lands*, a matrix times a vector was a combination of the columns of the matrix. So "every column of $A$ is a combination of the columns of $Q$" can be written as one product:

$$
A = QT
$$

Read it column by column: $Q$ times the first column of $T$ is $a_1$, and $Q$ times the second column of $T$ is $a_2$. So each column of $T$ holds one recipe. $T$ has two rows and two columns, and one of its four entries is 0.

![Your $A$, and the $Q$ that you found: the first two columns of your rotation. $T$ is for you to fill.](figure:factor_cells)

Gram–Schmidt found $Q$ and dropped the numbers of $T$. Keeping them costs nothing, and then nothing about $A$ is lost: $Q$ says which way the frame points, and $T$ says how your two arrows sit in it.

## A use for $T$

Here is a vector made from your two arrows:

$$
b = {{ k3.recipe }} = {{ k3.b | tex }}
$$

![Your $a_1$, $a_2$ and $b$. The gray patch is a piece of the plane of $a_1$ and $a_2$; $b$ lies in it.](figure:your_b)

$b$ lies in the plane of $a_1$ and $a_2$, and $q_1$, $q_2$ are an orthonormal basis of that plane. So $b$ has coordinates in the frame: two numbers $y_1$ and $y_2$ with

$$
b = y_1\,q_1 + y_2\,q_2
$$

There is a long way to these two numbers and a short one. Both give the same $y$.

## What to submit

- $T$: two rows of two boxes, entry by entry as you would write it on paper.
- $y$: $y_1$ in the top box, $y_2$ in the bottom box.

Both must be exact. Before you send $T$, multiply: $QT$ must give your $A$ back.
