---
title: Two cameras
kind: answer
fields: [R12, X2]
label_R12: "The rotation $R_{12}$ with $X_2 = R_{12}\,X_1 + t_{12}$ for every point, for the cameras $X_1 = R_1 X + t_1$ and $X_2 = R_2 X + t_2$ with $R_1 = {{ k3.R1_small }}$ and $R_2 = {{ k3.R2_small }}$: entry by entry as you would write it on paper, a fraction as 2/{{ pair.den }}"
label_X2: "The coordinates $X_2$ in camera 2 of the point that has $X_1 = ({{ pair.X1 | join(', ') }})$ in camera 1, for $t_1 = ({{ pair.t1 | join(', ') }})$ and $t_2 = ({{ pair.t2 | join(', ') }})$: its three entries from top to bottom"
---
## Two cameras on one body

A robot carries two cameras. The robot has coordinates of its own, the **body** coordinates, and each camera has a pose that leads from the body into that camera:

$$
X_1 = R_1\,X + t_1 \qquad X_2 = R_2\,X + t_2
$$

Here $X$ holds the body coordinates of a point, $X_1$ its coordinates in camera 1 and $X_2$ its coordinates in camera 2.

Two cameras together can measure depth, and for that they must know each other. What stereo code works with is the pose that leads from camera 1 straight into camera 2:

$$
X_2 = R_{12}\,X_1 + t_{12}
$$

The body does not appear in it. OpenCV's `stereoCalibrate` returns exactly this pair, and rectification and the essential matrix are built from it.

You have the two poses from the body. To go from camera 1 to camera 2, go through the body: lead a point back out of camera 1, then into camera 2.

## Your cameras

Camera {{ pair.aligned }} is mounted square to the body. Each of its axes lies along an axis of the body, so its rotation only moves coordinates to other places and changes signs. Camera {{ k3.other }} is mounted at a slant.

$$
R_1 = {{ k3.R1 }} \qquad t_1 = {{ pair.t1 | tex }}
$$

$$
R_2 = {{ k3.R2 }} \qquad t_2 = {{ pair.t2 | tex }}
$$

Camera 1 also measures depth, and it reports a point $P$ of the scene in its own coordinates:

$$
X_1 = {{ pair.X1 | tex }}
$$

![Your two cameras and the point $P$, in body coordinates. Each camera looks from the tip of its pyramid towards the base, and the small triangle marks the top of its image. The thin dashed lines go straight down to one level, to show how high each thing is.](figure:two_cameras)

## Task

1. Find $R_{12}$, the rotation of the pose that leads from camera 1 into camera 2.
2. Find $X_2$, the coordinates of $P$ in camera 2.

## What to submit

- $R_{12}$: three rows of three boxes, entry by entry as you would write it on paper. Type a fraction as `2/{{ pair.den }}`.
- $X_2$: its three entries from top to bottom. They are whole numbers.

Both must be exact.

## Note

On the way from camera 1 to camera 2 the point passes through body coordinates. For your numbers they are whole, so they make a good place to stop and check.
