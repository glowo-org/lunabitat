---
title: A matrix times a vector
kind: answer
fields: [Ax, Ae]
label_Ax: "$Ax$ for $A = {{ A | tex }}$ and $x = {{ x | tex }}$: the first entry in the top box, the second in the bottom box"
label_Ae: "$A e_{{ k }}$ for the same $A$ and $e_{{ k }} = {{ ek | tex }}$"
---
A **matrix** is a rectangle of numbers. Read it one **column** at a time: each column is a vector, so each column is an arrow.

$$
A = \begin{bmatrix} 2 & 1 \\ -1 & 3 \end{bmatrix} \qquad a_1 = \begin{bmatrix} 2 \\ -1 \end{bmatrix} \qquad a_2 = \begin{bmatrix} 1 \\ 3 \end{bmatrix}
$$

To **multiply** $A$ by a vector $x$, walk $x_1$ steps along the first arrow, then $x_2$ steps along the second. The place where you stop is $Ax$. So $Ax$ is a linear combination of the columns, and the entries of $x$ are its coefficients, one for each column:

$$
A x = x_1\,a_1 + x_2\,a_2 \qquad \text{where} \quad x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
$$

![Left: the two columns of the example. Right: $Ax$ for $x = (3, -2)$. Three steps along $a_1$, then two steps backwards along $a_2$, because $-2$ is negative.](figure:example_walk)

For $x = (3, -2)$, the walk of the picture in numbers:

$$
3 \begin{bmatrix} 2 \\ -1 \end{bmatrix} - 2 \begin{bmatrix} 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 6 \\ -3 \end{bmatrix} - \begin{bmatrix} 2 \\ 6 \end{bmatrix} = \begin{bmatrix} 4 \\ -9 \end{bmatrix}
$$

## Task

Your matrix and your vector:

$$
A = {{ A | tex }} \qquad x = {{ x | tex }}
$$

![The two columns of your $A$, as arrows.](figure:your_columns)

The second question uses the vector $e_{{ k }} = ({{ ek | join(", ") }})$, which takes one step {% if k == 1 %}to the right and none up{% else %}up and none to the right{% endif %}.

1. Compute $Ax$.
2. Compute $A e_{{ k }}$.

## What to submit

The two vectors, each with its first entry in the top box and its second entry in the bottom box.
