---
title: A plane through noisy points
kind: answer
fields: [normal, d, rms]
label_normal: "A normal of the plane of best fit through your six points: any vector along it, its $x$ in the top box and its $z$ in the bottom box"
up_to_normal: scale
label_d: "The number $d$ of that plane, written $n \cdot p = d$ with the unit normal $n$ whose last entry is positive. Type a fraction as `23/4`"
label_rms: "The root mean square distance of your six points from that plane, in centimetres. Type a root as `sqrt(5/7)`"
---
The points of a cloud need not be colours. A robot looks at a flat board with a depth camera, which measures where the points of a surface are in space. Here are six points of the board, one per row, in centimetres. The $z$ axis points up.

$$
P = {{ plane.P | tex }}
$$

![Your six points in space. A dashed line joins each point to the floor, the plane $z = 0$.](figure:board_points)

The board is flat, but every measurement is a little off, so no plane holds all six points. The robot needs the **plane of best fit**: the plane with the smallest mean squared distance from the points. The distance of a point from a plane is measured at a right angle to the plane, as *Lines That Almost Meet* measured from a line. *The Line Nobody Is On* fitted a plane too, but it measured along one axis only.

A plane is written $n \cdot p = d$. Here $n$ is its **unit normal**, a vector of length 1 at a right angle to the plane, and $d$ is a number. The plane holds the points $p$ of space for which $n \cdot p$ is exactly $d$.

## Your cloud

The covariance matrix of your six points is

$$
C = \frac{1}{6} {{ plane.S | tex }}
$$

It has three eigenvectors at right angles to one another. Two of them are

$$
u = {{ plane.u | tex }} \qquad w = {{ plane.w | tex }}
$$

and each of these two has a larger eigenvalue than the third.

## Task

1. Find a normal of the plane of best fit through your six points.
2. Find the number $d$ of that plane.
3. Find the root mean square distance of your six points from it: square the six distances, take their mean, and then the root.

## What to submit

- The normal: any vector along it, of any length and with either sign. Its $x$ goes in the top box.
- $d$: one number, for the unit normal whose last entry is positive. Type a fraction as `23/4`.
- The root mean square distance, in centimetres: one number. Type a root as `sqrt(5/7)`.

<!-- hints -->
Which way do the points of a flat board spread least?

<!-- hint -->
For $d$: where is the middle of the cloud?

<!-- hint -->
With a sign, the six distances are scores. Can $C$ give their variance?
<!-- /hints -->
