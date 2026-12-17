---
title: Scale and add
kind: answer
fields: [p]
label_p: "$p = {{ expr }}$ for $u = {{ u | tex }}$ and $v = {{ v | tex }}$: the $x$ entry in the top box, the $y$ entry in the bottom box"
---
Look at an arrow on squared paper. It goes $u_x$ steps to the right and $u_y$ steps up (a negative number goes left or down). Write these two numbers in a column, and you have a **vector**:

$$
u = \begin{bmatrix} u_x \\ u_y \end{bmatrix}
$$

The column and the arrow are the same vector. You compute with the numbers, and the arrow shows you what the computation did.

You can do two things with vectors.

- **Scale.** Multiply a vector by a number $c$, and every entry is multiplied by $c$. The arrow gets $c$ times as long, and a negative $c$ makes it point the opposite way.
- **Add.** Add two vectors entry by entry. With arrows: walk along $u$, then walk along $v$ from where you stopped.

![Left: $u$, $3u$ and $-u$ lie on one line. Right: walk along $u$, then along $v$, and you reach $u + v$.](figure:scale_and_add)

Do both at once, and you get a **linear combination** of $u$ and $v$:

$$
a\,u + b\,v
$$

The numbers $a$ and $b$ are its **coefficients**. Read it as a walk: $a$ steps along $u$, then $b$ steps along $v$. A negative coefficient means steps backwards.

For example, take $u = (2, 1)$ and $v = (1, -3)$, written as rows here to save space. Then

$$
3u - 2v = \begin{bmatrix} 6 \\ 3 \end{bmatrix} - \begin{bmatrix} 2 \\ -6 \end{bmatrix} = \begin{bmatrix} 4 \\ 9 \end{bmatrix}
$$

![The same sum as a walk: three steps along $u$ take you to $(6, 3)$, then two steps backwards along $v$ take you to $(4, 9)$.](figure:example_walk)

## Task

Your two vectors:

$$
u = {{ u | tex }} \qquad v = {{ v | tex }}
$$

![Your $u$ and $v$, as arrows.](figure:your_arrows)

Compute $p = {{ expr }}$.

## What to submit

The two entries of $p$: the $x$ entry (to the right) in the top box, the $y$ entry (up) in the bottom box.
