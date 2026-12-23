---
title: A table of points
kind: answer
fields: [Q]
label_Q: "The table $Q$ whose row $i$ is the point $M p_i$, for $M = {{ M | tex }}$ and the points $p_1, p_2, p_3$ in the rows of $P = {{ P | tex }}$: one point per row, $x$ on the left and $y$ on the right"
---
A table with one point per row is a matrix. So one product of two matrices can move all its points at once. For that you need two definitions.

**The product $AB$.** Its entry in row $i$ and column $j$ is the dot product of row $i$ of $A$ and column $j$ of $B$.

![Row 1 of $A$ (blue) meets column 2 of $B$ (orange): their dot product is the entry in row 1 and column 2 of $AB$ (purple).](figure:product_example)

A row of $A$ meets a column of $B$, so the two need the same number of entries. $AB$ has as many rows as $A$ and as many columns as $B$. A vector is a matrix with one column, and $Ax$ is this same product.

**The transpose $A^\top$** is $A$ with its rows written as columns:

$$
\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^\top = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}
$$

So a point $p$, a column, becomes the row $p^\top$.

## Your table

$$
M = {{ M | tex }} \qquad P = {{ P | tex }}
$$

$M$ is the matrix of a map of the plane: it sends the point $p$, written as a column, to $Mp$. Row $i$ of $P$ is $p_i^\top$, the point $p_i$ written as a row.

![Your table $P$, one point per row, and its three points in the plane.](figure:your_table)

## Task

Send every point of the table through the map: compute the table $Q$, laid out like $P$, whose row $i$ is the point $M p_i$.

## What to submit

$Q$, three rows of two boxes: row $i$ holds the point $M p_i$, with $x$ on the left and $y$ on the right.

<!-- hints -->
One product can move the whole table. To find it, write one number of $Q$, the $x$ of $M p_1$, as a dot product. Where do its numbers stand in $M$ and in $P$? What does a product $AB$ take from each side?

<!-- hint -->
Row $i$ of a product comes from row $i$ of its left factor. Row $i$ of $Q$ comes from the point in row $i$ of $P$. So which matrix stands on the left? And what must the columns of the other one be?
<!-- /hints -->

## Note

You can go point by point. numpy does not: it gets the whole of $Q$ from $P$ with one product of two matrices. Work out which product before you submit.
