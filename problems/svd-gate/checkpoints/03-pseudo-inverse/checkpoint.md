---
title: "Pseudo-inverse: from readings back to a flow"
kind: answer
skills: [pseudo-inverse]
fields: [Ap, f, f1]
label_Ap: "The pseudo-inverse $A^+$ of $A = {{ A | tex }}$: two rows of three. You may reduce its fractions or not"
label_f: "The flow $f = A^+ b$ for $b = {{ b | tex }}$: $u$ in the top box, $v$ in the bottom box"
label_f1: "The flow $f_1 = A_1^+ b$ of the edge $A_1 = {{ k2.A1 | tex }}$, for the same $b$: $u$ in the top box, $v$ in the bottom box"
---
A frame arrives, and the three pixels of your first window read $b$:

$$
A = {{ A | tex }} \qquad b = {{ b | tex }}
$$

![The plane of flows. Line $i$ holds the flows for which pixel $i$ would read exactly $b_i$.](figure:frame_lines)

The **pseudo-inverse** $M^+$ of a matrix $M$ gives, for every $b$, a least-squares solution of $M\,x \approx b$: the vector $M^+ b$. Where there are many, it gives the shortest.

The tracker asks the same of the edge from checkpoint 2, for the same $b$:

$$
A_1 = {{ k2.A1 | tex }}
$$

## What to submit

- $A^+$: two rows of three. You may reduce its fractions or not.
- $f = A^+ b$: $u$ in the top box, $v$ in the bottom box.
- $f_1 = A_1^+ b$, in the same order.
