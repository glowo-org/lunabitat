---
title: Turned or only stretched
kind: answer
fields: [Au, Aw, lam]
label_Au: "$Au$ for $A = {{ A | tex }}$ and $u = {{ u | tex }}$: its two entries, the first coordinate in the top box"
label_Aw: "$Aw$ for $w = {{ w | tex }}$: its two entries, the first coordinate in the top box"
label_lam: "The factor $\lambda$ of the arrow that keeps its direction: the number with $Au = \lambda\,u$ or $Aw = \lambda\,w$, with its sign"
---
Before you look for the directions that stay, make sure that you can tell when you have one.

An arrow $v$, not the zero vector, **keeps its direction** under a map $A$ when $Av$ is a multiple of $v$:

$$
Av = \lambda\,v
$$

Such a $v$ is called an **eigenvector** of $A$. The number $\lambda$ is its **eigenvalue**: the factor by which $A$ stretches it. The factor may be negative. Then $Av$ points the opposite way, but it still lies on the line of $v$.

The map of the opening picture is $E = \begin{bmatrix} 2 & 1 \\[0.3em] \tfrac12 & \tfrac32 \end{bmatrix}$. It sends $(2, 1)$ to $(5, \tfrac52)$, which is $\tfrac52 \cdot (2, 1)$: an eigenvector with the eigenvalue $\tfrac52$. It sends $(2, 0)$ to $(4, 1)$, which is no multiple of $(2, 0)$: that arrow is turned.

## Your warp

A tracker reports the warp of a patch between two frames:

$$
A = {{ A | tex }}
$$

You draw two arrows on the patch in the first frame:

$$
u = {{ u | tex }} \qquad w = {{ w | tex }}
$$

![Your two arrows in the first frame.](figure:your_arrows)

One of the two keeps its direction under $A$. The other is turned.

## Task

1. Compute $Au$ and $Aw$, the two arrows in the second frame.
2. Give the factor $\lambda$ of the arrow that keeps its direction.

## What to submit

- $Au$ and $Aw$: two entries each, the first coordinate in the top box.
- $\lambda$: one number, with its sign.

All three are whole numbers and must be exact.
