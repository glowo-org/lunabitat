---
title: One camera, in space
kind: answer
fields: [Pp, X]
label_Pp: "The pseudo-inverse $P^+$ of $P = {{ P | tex }}$, the matrix for which $P^+ p$ is the shortest $X$ with $PX = p$, for every $p$: three rows of two entries"
label_X: "The point $P^+ p$ for $p = {{ pix | tex }}$: $x$ in the top box, $y$ in the middle, $z$ in the bottom box"
---
Now the point is in space, $X = (x, y, z)$, and there is one camera. From far away it draws space on its image as the drawing of *Where the Basis Lands* did: with a matrix $P$ of two rows and three columns. Each row gives one reading, as before. So the camera reports two numbers, the image point $p = PX$:

$$
P = {{ P | tex }} \qquad p = {{ pix | tex }}
$$

![The image of your camera. The three arrows are what it draws of one step along the $x$, the $y$ and the $z$ axis of space: the columns of $P$. The black point is $p$, where it draws your point.](figure:your_camera)

Two equations for three unknowns: one image cannot say where in space the point is. A whole line of points is drawn at $p$. It is a line of sight of the camera.

Of all these points, take the one nearest to the origin: the shortest $X$ with $PX = p$. For a matrix with independent rows, such as your $P$, the pseudo-inverse $P^+$ is the matrix that gives this point for every $p$: $X = P^+ p$.

You may use one fact: the shortest point is a mix of the two rows of $P$, so $X = P^\top c$ for some $c$ with two entries. The page after this one shows why.

## What to submit

- $P^+$: three rows of two entries. Type a fraction as `5/11`.
- The point $P^+ p$: $x$ in the top box, $y$ in the middle, $z$ in the bottom box.

<!-- hints -->
What must the camera report for $P^\top c$?

<!-- hint -->
Which matrix takes $p$ to $c$? And $c$ to $X$?
<!-- /hints -->
