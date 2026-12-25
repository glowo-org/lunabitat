---
title: "Diagonalization: some frames ahead"
kind: answer
skills: [diagonalization]
fields: [c, xn]
label_c: "The coordinates $c$ of $x_0 = ({{ x0 | join(', ') }})$ in the basis $v_1 = ({{ sh.v1 | join(', ') }})$, $v_2 = ({{ sh.v2 | join(', ') }})$, so that $x_0 = c_1 v_1 + c_2 v_2$: $c_1$ in the top box, $c_2$ in the bottom box"
label_xn: "The corner in frame {{ n }}, $x_{ {{ n }} } = U^{ {{ n }} } x_0$, for the matrix $U$ with $\mu_1 = {{ sh.m1 }}$ for $v_1$ and $\mu_2 = {{ sh.m2 }}$ for $v_2$: its $x$ entry in the top box"
---
Later in the video the camera moves in another way, and the patch is warped by another matrix $U$. It keeps the two lines of $W$, but with other eigenvalues, $U v_1 = \mu_1 v_1$ and $U v_2 = \mu_2 v_2$:

$$
\mu_1 = {{ sh.m1 }}, \ v_1 = {{ sh.v1 | tex }} \qquad\qquad \mu_2 = {{ sh.m2 }}, \ v_2 = {{ sh.v2 | tex }}
$$

Count the frames from here. In frame 0, one corner of the patch is at $x_0 = ({{ x0 | join(', ') }})$. Every frame moves it again: $x_1 = U x_0$, then $x_2 = U x_1$, and so on.

![The patch in frame 0, with its corner $x_0$.](figure:your_corner)

## What to submit

- The **coordinates** $c$ of $x_0$ in the basis of the $v_1$ and $v_2$ above, the two numbers with $x_0 = c_1 v_1 + c_2 v_2$: $c_1$ in the top box, $c_2$ in the bottom box.
- The corner in frame {{ n }}, $x_{ {{ n }} } = U^{ {{ n }} } x_0$: its $x$ entry in the top box.
