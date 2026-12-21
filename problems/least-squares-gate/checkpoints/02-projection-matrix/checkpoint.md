---
title: "Projection: what no flow explains"
kind: answer
skills: [projection-matrix]
fields: [P, e]
label_P: "The matrix $P$ that projects onto the plane of the columns of $A = {{ win.A | tex }}$: three rows of three boxes, entry by entry as you would write it on paper"
label_e: "The part of $b = {{ k2.b | tex }}$ that no flow explains, $e = b - P\,b$: pixel 1 in the top box, pixel 3 in the bottom box"
---
The window is the same, so $A$ is the same:

$$
A = {{ win.A | tex }}
$$

Call its columns $a_1$ and $a_2$: the $I_x$ of the three pixels, and their $I_y$. Whatever the flow is, the fitted values $A\,f = u\,a_1 + v\,a_2$ are a mix of these two columns.

In frame 2 the three pixels read $I_t = ({{ k2.it_list }})$, so

$$
b = {{ k2.b | tex }}
$$

![The columns of your $A$ as arrows in space, $a_1$ blue and $a_2$ orange, with a piece of the plane of all their mixes (gray). The $b$ of frame 2 (black) is not in that plane. The axes 1, 2 and 3 are the three pixels, and a dashed line joins each tip to the floor.](figure:second_space)

## What to submit

- The matrix $P$ that **projects onto the plane of the columns** of $A$: three rows of three boxes, entry by entry as you would write it on paper. Its entries are fractions. You may reduce them or not: the form reads `12/33` and `4/11` as the same number.
- The part of $b$ that **no flow explains**, $e = b - P\,b$: pixel 1 in the top box, pixel 3 in the bottom box.

Both must be exact. The checkpoint passes when both are right.
