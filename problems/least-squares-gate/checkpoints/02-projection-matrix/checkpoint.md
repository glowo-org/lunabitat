---
title: "Projection: what no flow explains"
kind: answer
skills: [orthogonal-projection]
fields: [P, e]
label_P: "The matrix $P$ that projects onto the plane of the columns of $A = {{ win.A | tex }}$: three rows of three boxes, entry by entry as you would write it on paper"
label_e: "The part of $b = {{ k2.b | tex }}$ that no flow explains, $e = b - P\,b$: pixel 1 in the top box, pixel 3 in the bottom box"
---
The same window, in frame 2. Now the three pixels read $I_t = ({{ k2.it_list }})$:

$$
A = {{ win.A | tex }} \qquad b = {{ k2.b | tex }}
$$

The columns of $A$ are $a_1$ and $a_2$. They are arrows in a space with one axis for each pixel, and their mixes $u\,a_1 + v\,a_2$ fill a plane, the **plane of the columns**.

![The columns $a_1$ (blue) and $a_2$ (orange), a piece of their plane (gray), and the $b$ of frame 2 (black), which is not in that plane. The axes 1, 2 and 3 are the three pixels, and a dashed line joins each tip to the floor.](figure:second_space)

## What to submit

- The matrix $P$ that **projects onto the plane of the columns** of $A$, entry by entry as you would write it on paper. You may reduce its fractions or not.
- The part of $b$ that **no flow explains**, $e = b - P\,b$: pixel 1 in the top box, pixel 3 in the bottom box.
