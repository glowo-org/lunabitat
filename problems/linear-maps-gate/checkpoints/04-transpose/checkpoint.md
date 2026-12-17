---
title: "Transpose: a table of points"
kind: answer
skills: [transpose]
fields: [W]
label_W: "The matrix $W$ for which `P @ W` holds, row by row, the points of a table `P` (one point per row, $x$ on the left and $y$ on the right) after the two steps in the order first $B = {{ B | tex }}$, then $A = {{ A | tex }}$: entry by entry as you would write it on paper"
---
Augmentation code often picks the order of its steps at random as well. For the next sample, the same two steps run in the other order: **first $B$, then $A$**.

$$
A = {{ A | tex }} \qquad B = {{ B | tex }}
$$

The training code does not store its points as columns. It stores them the way numpy does: in a table `P` with **one point per row**, $x$ in the left column and $y$ in the right one. For the four corners of the patch, the table is

$$
P = {{ table | tex }}
$$

![The patch on your screen, with $y$ down. The number at each corner is its row in $P$.](figure:the_table)

The code moves the whole table with one product, the table on the left:

```python
P_new = P @ W
```

`@` is numpy's product of two matrices. Row $i$ of `P_new` must be the point of row $i$ of `P` after both steps, first $B$, then $A$, stored as in `P`: $x$ on the left, $y$ on the right.

## What to submit

The matrix $W$, entry by entry as you would write it on paper: the form shows two rows of two boxes.
