---
title: A matrix times a vector
kind: answer
fields: [Ax, Ae]
label_Ax: "$Ax$ for $A = {{ A | tex }}$ and $x = {{ x | tex }}$: the first entry in the top box, the second in the bottom box"
label_Ae: "$A e_{{ k }}$ for the same $A$ and $e_{{ k }} = {{ ek | tex }}$"
---
A **matrix** is a rectangle of numbers. This one has two rows and two columns:

$$
A = \begin{bmatrix} 2 & 1 \\ -1 & 3 \end{bmatrix}
$$

Do not read it row by row, like a line of text. Read it one **column** at a time. Each column is a vector, so each column is an arrow:

$$
a_1 = \begin{bmatrix} 2 \\ -1 \end{bmatrix} \qquad a_2 = \begin{bmatrix} 1 \\ 3 \end{bmatrix}
$$

Now take a vector $x$ with two entries. To **multiply** $A$ by $x$, walk $x_1$ steps along the first arrow, then $x_2$ steps along the second. The place where you stop is $Ax$.

![Left: the two columns of the example, as arrows. Right: $Ax$ for $x = (3, -2)$. Three steps along $a_1$, then two steps backwards along $a_2$, because $-2$ is negative.](figure:example_walk)

You already know this walk. It is a linear combination of the columns, and the entries of $x$ are its coefficients:

$$
A x = x_1\,a_1 + x_2\,a_2 \qquad \text{where} \quad x = \begin{bmatrix} x_1 \\ x_2 \end{bmatrix}
$$

So $x$ needs one entry for each column of $A$, and the result $Ax$ is again a vector with two entries. Here is the walk of the picture in numbers, for $x = (3, -2)$ (written as a row to save space):

$$
3 \begin{bmatrix} 2 \\ -1 \end{bmatrix} - 2 \begin{bmatrix} 1 \\ 3 \end{bmatrix} = \begin{bmatrix} 6 \\ -3 \end{bmatrix} - \begin{bmatrix} 2 \\ 6 \end{bmatrix} = \begin{bmatrix} 4 \\ -9 \end{bmatrix}
$$

## Task

Your matrix and your vector:

$$
A = {{ A | tex }} \qquad x = {{ x | tex }}
$$

![The two columns of your $A$, as arrows.](figure:your_columns)

The second question uses the vector

$$
e_{{ k }} = {{ ek | tex }}
$$

which takes one step {% if k == 1 %}to the right and none up{% else %}up and none to the right{% endif %}.

1. Compute $Ax$.
2. Compute $A e_{{ k }}$.

## What to submit

The two vectors $Ax$ and $A e_{{ k }}$, each with its first entry in the top box and its second entry in the bottom box.
