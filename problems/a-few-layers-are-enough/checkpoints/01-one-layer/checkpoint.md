---
title: One layer
kind: answer
fields: [col, row]
label_col: "The column $c$ with $A = c\,r^\top$ for $A = {{ stripes.A | tex }}$ and $c_1 = {{ stripes.top }}$: its three entries, $c_1$ in the top box"
label_row: "The row $r^\top$: its three entries, from left to right"
---
Start with a patch that is one layer, and find the column and the row that it is made of.

**A column times a row.** Take a column $c$ with $m$ entries and a row $r^\top$ with $n$ entries. Their product $c\,r^\top$, in this order, is the outer product of *Two Stretches at Right Angles*: a table with $m$ rows and $n$ columns. Its entry in row $i$ and column $j$ is $c_i\,r_j$:

$$
\begin{bmatrix} 2 \\ 5 \end{bmatrix} \begin{bmatrix} 1 & 0 & 7 \end{bmatrix} = \begin{bmatrix} 2 & 0 & 14 \\ 5 & 0 & 35 \end{bmatrix}
$$

## Your patch

Here is a patch of striped cloth, three rows of three pixels. The stripes are the same in every row. The cloth hangs in folds, so the light changes from row to row.

$$
A = {{ stripes.A | tex }}
$$

![Your patch. A larger number is a brighter pixel.](figure:striped_patch)

This patch is one layer: $A = c\,r^\top$. The row $r^\top$ holds the stripes, and the column $c$ holds the light on each row of pixels.

Many pairs give the same patch: make $c$ twice as large and $r$ half as large, and no pixel changes. So one number is fixed for you. The light on the top row is $c_1 = {{ stripes.top }}$.

## What to submit

- $c$: its three entries, from top to bottom. The top one is ${{ stripes.top }}$.
- $r^\top$: its three entries, from left to right.

With $c_1 = {{ stripes.top }}$, only one pair passes.
