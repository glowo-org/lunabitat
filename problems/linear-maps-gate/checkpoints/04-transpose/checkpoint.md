---
title: "Transpose: a table of points"
kind: answer
skills: [matrix-transpose]
fields: [W]
label_W: "The matrix $W$ for which `P @ W` holds, row by row, the points of a table `P` (one point per row, $x$ on the left and $y$ on the right) after the two steps in the order first $B = {{ B | tex }}$, then $A = {{ A | tex }}$: entry by entry as you would write it on paper"
---
For the next image, the same two steps run in the other order: **first $B$, then $A$**.

$$
A = {{ A | tex }} \qquad B = {{ B | tex }}
$$

This time the points are not columns. The code stores them in a table `P` with **one point per row**, $x$ in the left column and $y$ in the right one. For the four corners of the patch, the table is

$$
P = {{ table | tex }}
$$

![The patch on your screen, with $y$ down. The number at each corner is its row in $P$.](figure:the_table)

The code moves the whole table with one product:

```python
P_new = P @ W
```

`@` is numpy's product of two matrices. Row $i$ of `P_new` must be the point of row $i$ of `P` after both steps, stored as in `P`.

## What to submit

The matrix $W$, entry by entry as you would write it on paper.
