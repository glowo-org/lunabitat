---
title: Colours along their own axes
kind: answer
fields: [coords, jitter]
label_coords: "The coordinates $c$ of the pixel $x = ({{ colour.x | join(', ') }})$ in the axes $q_1$, $q_2$, $q_3$ of your photo: $c_1$ in the top box, $c_3$ in the bottom box"
label_jitter: "The pixel $x = ({{ colour.x | join(', ') }})$ after a step of ${{ three.alpha }}$ standard deviations along $q_1$: red in the top box, green in the middle, blue in the bottom box"
---
Now take all three numbers of a pixel: red, green and blue, each from 0 to 255. The pixels of a photo are then a cloud in space, with a mean colour $\mu$ and a covariance matrix $C$ of three rows and three columns.

## Your photo

$$
\mu = {{ colour.mu | tex }} \qquad C = {{ colour.C | tex }}
$$

Every entry of $C$ is positive: a pixel with more of one colour mostly has more of the other two as well.

A symmetric matrix of this size has three eigenvalues, and three unit eigenvectors at right angles to one another. For your $C$ they are

$$
\lambda_1 = {{ colour.lams[0] }}, \ q_1 = {{ three.qcol[0] }} \qquad \lambda_2 = {{ colour.lams[1] }}, \ q_2 = {{ three.qcol[1] }} \qquad \lambda_3 = {{ colour.lams[2] }}, \ q_3 = {{ three.qcol[2] }}
$$

These are the principal directions of the colours of your photo. All three axes start at the mean colour.

![Each strip starts at the mean colour of your photo, in the middle, and goes two standard deviations of the cloud to each side along one axis.](figure:colour_axes)

**Coordinates.** Every pixel $x$ can be reached from the mean along the three axes:

$$
x = \mu + c_1\, q_1 + c_2\, q_2 + c_3\, q_3
$$

The numbers $c_1$, $c_2$, $c_3$ are the **coordinates** of the pixel in the axes of the photo.

**A step along an axis.** A network should know an object again in another light. So it is trained on photos whose colours have been changed a little. One change that looks natural moves a pixel along $q_1$, by some multiple $\alpha$ of the standard deviation that the cloud has along $q_1$. The other two coordinates of the pixel stay as they are.{% if three.alpha_negative %} A negative $\alpha$ moves against $q_1$.{% endif %}

## Task

1. Find the coordinates $c$ of the pixel $x = ({{ colour.x | join(', ') }})$ in the axes of your photo.
2. Move this pixel along $q_1$ by $\alpha = {{ three.alpha }}$ standard deviations, and give the new pixel in red, green and blue.

## What to submit

- $c$: the coordinate $c_1$ in the top box, then $c_2$ and $c_3$.
- The new pixel: red in the top box, green in the middle, blue in the bottom box.

For your pixel all six numbers are whole.

<!-- hints -->
For $c$: how much of $q_2$ lies along $q_1$? And of $x - \mu$?

<!-- hint -->
For the step: is $\lambda_1$ a variance, or a standard deviation?
<!-- /hints -->
