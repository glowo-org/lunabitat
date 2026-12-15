---
title: A table of points
kind: answer
fields: [Q]
label_Q: "The table $Q$ whose row $i$ is the point $M p_i$, for $M = {{ M | tex }}$ and the points $p_1, p_2, p_3$ in the rows of $P = {{ P | tex }}$: one point per row, $x$ on the left and $y$ on the right"
---
Three points of the plane, kept the way numpy and OpenCV keep them, are a table with three rows and two columns:

$$
P = \begin{bmatrix} x_1 & y_1 \\ x_2 & y_2 \\ x_3 & y_3 \end{bmatrix}
$$

Each row is one point. A table is a matrix, and moving all its points through a map at once is a matter of multiplying matrices. That takes two tools which *Where the Basis Lands* did not need.

## The product of two matrices

Let $B$ have the columns $b_1, b_2, \dots, b_k$, and let $A$ have as many columns as $B$ has rows, so that $A$ can be applied to each $b_j$. The **product** $AB$ is the matrix with the columns $A b_1, A b_2, \dots, A b_k$:

$$
AB = \begin{bmatrix} A b_1 & A b_2 & \cdots & A b_k \end{bmatrix}
$$

Computed by rows, each entry of $A b_j$ is a row of $A$ dotted with $b_j$. So the entry of $AB$ in row $i$ and column $j$ is

$$
(\text{row } i \text{ of } A) \cdot (\text{column } j \text{ of } B)
$$

For example,

$$
\begin{bmatrix} 1 & 2 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} 3 & 1 \\ 2 & 4 \end{bmatrix} = \begin{bmatrix} 1 \cdot 3 + 2 \cdot 2 & 1 \cdot 1 + 2 \cdot 4 \\ 0 \cdot 3 + (-1) \cdot 2 & 0 \cdot 1 + (-1) \cdot 4 \end{bmatrix} = \begin{bmatrix} 7 & 9 \\ -2 & -4 \end{bmatrix}
$$

Three facts about it:

- **Shapes.** The rows of the left factor meet the columns of the right factor, so the two must have the same number of entries. A matrix with $m$ rows and $n$ columns times one with $n$ rows and $k$ columns has $m$ rows and $k$ columns. A vector is a matrix with one column, and $Ax$ is this same product.
- **Meaning.** $(AB)x = A(Bx)$ for every vector $x$: the one matrix $AB$ does what $B$ and then $A$ do in turn. In a longer product the brackets can sit anywhere, $(AB)C = A(BC)$.
- **Order.** The factors cannot be swapped. With the two matrices above, the other order gives

$$
\begin{bmatrix} 3 & 1 \\ 2 & 4 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} 3 & 5 \\ 2 & 0 \end{bmatrix}
$$

## The transpose

The **transpose** $A^\top$ of a matrix $A$ is $A$ with its rows written as columns: row 1 of $A$ is column 1 of $A^\top$, row 2 is column 2, and so on.

$$
\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^\top = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

The entry in row $i$ and column $j$ of $A^\top$ is the entry in row $j$ and column $i$ of $A$. A matrix with $m$ rows and $n$ columns becomes one with $n$ rows and $m$ columns, and transposing twice gives the matrix back. A column vector transposed is a row: for $p = \begin{bmatrix} x \\ y \end{bmatrix}$, $p^\top = \begin{bmatrix} x & y \end{bmatrix}$. So row $i$ of the table $P$ is $p_i^\top$, the point $p_i$ lying on its side.

You have met a transpose before, as a slip. In *Where the Basis Lands*, the landing points copied into a matrix as rows gave the transpose of the right matrix, which was the matrix of another map.

<!-- page -->

## Your table

$$
M = {{ M | tex }} \qquad P = {{ P | tex }}
$$

$M$ is the matrix of a map of the plane: it sends the point $p$, written as a column, to $Mp$. The rows of $P$ are three points $p_1$, $p_2$, $p_3$, each with $x$ on the left and $y$ on the right.

## Task

Send every point of the table through the map. Compute the table $Q$ that the code holds afterwards: row $i$ of $Q$ is the point $M p_i$, laid out as in $P$.

## What to submit

$Q$, three rows of two boxes: row $i$ holds the point $M p_i$, with $x$ on the left and $y$ on the right.

## Note

You can go point by point. numpy does not: it gets the whole of $Q$ out of $P$ with a single product of two matrices. Work out which product before you submit. The next page compares.
