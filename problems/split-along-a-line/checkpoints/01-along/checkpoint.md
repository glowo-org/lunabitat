---
title: The part along a direction
kind: answer
fields: [p]
label_p: "The projection $p$ of $v = {{ v | tex }}$ onto $d = {{ d | tex }}$"
shape_p: free
---
## A shadow on a line

Look at the figure. The direction $d$ draws a line through the origin: all the multiples $c\,d$. Now let light fall onto that line at a right angle. The vector $v$ casts a shadow on the line. That shadow is the **projection** of $v$ onto $d$, and we call it $p$.

![An example: $v = (3, 4)$ and $d = (2, 0)$. The shadow of $v$ is $p = (3, 0)$ (purple). What is left, $r = (0, 4)$ (green), meets the line at a right angle.](figure:split_idea)

So you can reach the tip of $v$ in two steps. First go along the line to the tip of $p$. Then go straight away from the line, at a right angle: that step is $r$.

$$
v = p + r, \qquad p = c\,d \ \text{ for some number } c, \qquad r \cdot d = 0
$$

Only one pair $p$, $r$ does this. The tip of $p$ is also the point of the line that is nearest to the tip of $v$.

In the example the line is the $x$ axis, so the shadow is easy to see. Your line is tilted.

## Your vectors

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

![Your $v$ (orange) and $d$ (blue), and the line through the origin along $d$.{% if dim == 3 %} The dashed lines join each point to the floor, the plane $z = 0$, straight above or below it.{% endif %}](figure:your_vectors)

## What to submit

The projection $p$ of $v$ onto $d$. Type it on one line; if your answer has several entries, put spaces between them, first coordinate first.

## Note

- Your $d$ does not have length 1, and nothing here asks it to.
- You can check your answer before you send it: take $p$ away from $v$, and what is left must be orthogonal to $d$.
