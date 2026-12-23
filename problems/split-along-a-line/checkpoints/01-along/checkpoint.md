---
title: The part along a direction
kind: answer
fields: [p]
label_p: "The projection $p$ of $v = {{ v | tex }}$ onto $d = {{ d | tex }}$"
shape_p: free
---
## A shadow on a line

The direction $d$ draws a line through the origin: all the multiples $c\,d$. Let light fall onto that line at a right angle, and the vector $v$ casts a shadow on it. That shadow is the **projection** $p$ of $v$ onto $d$. What is left of $v$ is $r$, at a right angle to the line, so its [dot product](concept:dot-product) with $d$ is 0:

$$
v = p + r, \qquad p = c\,d \ \text{ for some number } c, \qquad r \cdot d = 0
$$

![An example: $v = (3, 4)$ and $d = (2, 0)$. The shadow of $v$ is $p = (3, 0)$ (purple), and what is left is $r = (0, 4)$ (green).](figure:split_idea)

## Your vectors

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

![Your $v$ (orange) and $d$ (blue), and the line through the origin along $d$.{% if dim == 3 %} The dashed lines join each point to the floor, the plane $z = 0$.{% endif %}](figure:your_vectors)

## What to submit

The projection $p$ of $v$ onto $d$. Type it on one line; if your answer has several entries, put spaces between them, first coordinate first.

<!-- hints -->
Only the number $c$ is missing, and the right angle is what fixes it. Can you write that condition so that $c$ is the only unknown?

<!-- hint -->
Write $r$ as $v - c\,d$ and put it into $r \cdot d = 0$. Then solve for $c$. Your $d$ does not have length 1, and it need not: you need no angle and no square root.
<!-- /hints -->
