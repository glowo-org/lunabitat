---
title: The other whitening, and what stays
kind: answer
fields: [y, m2_new]
label_y: "Your detection ${{ which }} = ({{ sh.x | join(', ') }})$ whitened the second way (PCA whitening): the vector $u$, with its entry along $q_1 = {{ sh.q1 }}$ in the top box and its entry along $q_2 = {{ sh.q2 }}$ in the bottom box"
label_m2_new: "The squared Mahalanobis distance from the zoomed cloud to the new detection $g = ({{ g | join(', ') }})$. Every point $p$ of the old image has moved to ${{ sh.k }}\,p$; $g$ is already a position of the zoomed image"
---
Checkpoint 2 made your cloud round in one way. Two questions are left. Does another whitening give another distance? And does the distance change when the camera zooms?

$$
\mu = {{ mu | tex }} \qquad C = {{ C | tex }} \qquad {{ which }} = {{ sh.x | tex }}
$$

## Another whitening

Your $W$ of checkpoint 2 turns nothing: the axes of the cloud keep their directions. This way of whitening is called **ZCA whitening**.

A second way goes on from *Fewer Numbers per Point*: take the two coordinates of $p - \mu$ along the axes $q_1$ and $q_2$ of the cloud, and divide each by the standard deviation along its axis. The two numbers are the entries of a new vector $u$. This is **PCA whitening**.

The axes are the unit eigenvectors of $C$, the one of the larger eigenvalue first:

$$
\lambda_1 = {{ sh.lam1 }}, \ q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ sh.lam2 }}, \ q_2 = {{ sh.q2 }}
$$

An eigenvector may point either way along its line. Take these two with the signs they have here.

![Your track and your detection ${{ which }}$. The two arrows lie along $q_1$ and $q_2$, and each is one standard deviation long.](figure:own_axes)

## The camera zooms

Then the camera zooms {{ sh.zoom_how }}, and everything in the image becomes {{ sh.zoom_size }}. Positions are counted from the centre of the image, so every point moves from $p$ to

$$
p' = {{ sh.k }}\,p
$$

The predicted position moves in this way, and so does every place of the cloud. In the zoomed image the detector finds one more person, at $g = ({{ g | join(', ') }})$. This position is already in the coordinates of the zoomed image.

## Task

1. Whiten your detection ${{ which }}$ the second way: find $u$ for $p = {{ which }}$.
2. Find the squared Mahalanobis distance from the zoomed cloud to $g$.

## What to submit

- $u$: the entry along $q_1$ in the top box, the entry along $q_2$ in the bottom box. Type an entry such as $\frac{3}{\sqrt{13}}$ as `3/sqrt(13)`.
- The squared distance of $g$: one number.

<!-- hints -->
Where was $g$ before the camera zoomed?

<!-- hint -->
What does the zoom do to the half-axes of the cloud's ellipse?
<!-- /hints -->
