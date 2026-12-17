---
title: A table of points
kind: answer
fields: [Q]
label_Q: "The table $Q$ whose row $i$ is the point $M p_i$, for $M = {{ M | tex }}$ and the points $p_1, p_2, p_3$ in the rows of $P = {{ P | tex }}$: one point per row, $x$ on the left and $y$ on the right"
---
Three points of the plane, kept the way numpy and OpenCV keep them, make a table with three rows and two columns:

$$
P = \begin{bmatrix} x_1 & y_1 \\ x_2 & y_2 \\ x_3 & y_3 \end{bmatrix}
$$

Each row is one point. A table is a matrix. So when you move all its points through a map at once, you multiply two matrices. For that you need two tools that *Where the Basis Lands* did not use.

## The product of two matrices

Look at the grid below. $A$ is on the left, $B$ is on top, and their product $AB$ fills the corner where they meet. Each entry of $AB$ comes from the row of $A$ on its left and the column of $B$ above it: you take the dot product of the two.

![The product of the example below. Row 1 of $A$ (blue) meets column 2 of $B$ (orange), and their dot product is the entry in row 1 and column 2 of $AB$ (purple).](figure:product_example)

In symbols, the entry of $AB$ in row $i$ and column $j$ is

$$
(\text{row } i \text{ of } A) \cdot (\text{column } j \text{ of } B)
$$

Here is the whole example:

$$
\begin{bmatrix} 1 & 2 \\ 0 & -1 \end{bmatrix} \begin{bmatrix} 3 & 1 \\ 2 & 4 \end{bmatrix} = \begin{bmatrix} 1 \cdot 3 + 2 \cdot 2 & 1 \cdot 1 + 2 \cdot 4 \\ 0 \cdot 3 + (-1) \cdot 2 & 0 \cdot 1 + (-1) \cdot 4 \end{bmatrix} = \begin{bmatrix} 7 & 9 \\ -2 & -4 \end{bmatrix}
$$

There is a second way to read the same grid. Column $j$ of $AB$ is $A$ times column $j$ of $B$: if $B$ has the columns $b_1, \dots, b_k$, then

$$
AB = \begin{bmatrix} A b_1 & A b_2 & \cdots & A b_k \end{bmatrix}
$$

Three facts about the product:

- **Shapes.** A row of the left factor meets a column of the right factor, so they need the same number of entries. A matrix with $m$ rows and $n$ columns times one with $n$ rows and $k$ columns gives $m$ rows and $k$ columns. A vector is a matrix with one column, and $Ax$ is this same product.
- **Meaning.** $(AB)x = A(Bx)$ for every vector $x$: the one matrix $AB$ does what $B$ does and then what $A$ does. In a longer product you may put the brackets anywhere: $(AB)C = A(BC)$.
- **Order.** You cannot swap the factors. The two matrices above, in the other order, give

$$
\begin{bmatrix} 3 & 1 \\ 2 & 4 \end{bmatrix} \begin{bmatrix} 1 & 2 \\ 0 & -1 \end{bmatrix} = \begin{bmatrix} 3 & 5 \\ 2 & 0 \end{bmatrix}
$$

## The transpose

The **transpose** $A^\top$ of a matrix $A$ is $A$ with its rows written as columns: row 1 of $A$ becomes column 1 of $A^\top$, row 2 becomes column 2, and so on.

![Rows become columns: the blue row of $A$ is the blue column of $A^\top$, and the orange row is the orange column.](figure:transpose_example)

$$
\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^\top = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

The entry in row $i$ and column $j$ of $A^\top$ is the entry in row $j$ and column $i$ of $A$. So $m$ rows and $n$ columns become $n$ rows and $m$ columns, and if you transpose twice you get $A$ back.

A column vector, transposed, is a row: for $p = \begin{bmatrix} x \\ y \end{bmatrix}$, $p^\top = \begin{bmatrix} x & y \end{bmatrix}$. So row $i$ of the table $P$ is $p_i^\top$: the point $p_i$, lying on its side.

You have met a transpose before, as a mistake. In *Where the Basis Lands*, writing the landing points into a matrix as rows gave the transpose of the right matrix, and that was the matrix of another map.

<!-- page -->

## Your table

$$
M = {{ M | tex }} \qquad P = {{ P | tex }}
$$

$M$ is the matrix of a map of the plane: it sends the point $p$, written as a column, to $Mp$. The rows of $P$ are three points $p_1$, $p_2$, $p_3$, each with $x$ on the left and $y$ on the right.

![Your table $P$, one point per row, and its three points in the plane.](figure:your_table)

## Task

Send every point of the table through the map. Compute the table $Q$ that the code holds afterwards: row $i$ of $Q$ is the point $M p_i$, laid out as in $P$.

## What to submit

$Q$, three rows of two boxes: row $i$ holds the point $M p_i$, with $x$ on the left and $y$ on the right.

## Note

You can go point by point. numpy does not: it gets the whole of $Q$ from $P$ with one product of two matrices. Work out which product before you submit. The next page compares.
