---
title: Pinhole Camera Projection
tier: 1
rating: 1100
tags: [geometry, camera, 3d]
skills: [pinhole-camera, homogeneous-coordinates]
gist: Project 3D world points to pixel coordinates through K (R X + t).
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-6
tables: [points, K, R, expected]
samples: [0, 1]
---
To draw a 3D model over a photo, or to rebuild a scene from photos, you must know which pixel each point of space lands on. The **pinhole camera** model answers with a straight line from the point to the camera: the pixel is where that line crosses the image.

![The point $X$ lies on the ground, at $(2, 4, 0)$ along the world's axes (gray; the squares have side 1). From the camera, it is 4 forward, 1 to the right and 0.8 down. The green line crosses the image at the pixel shown on the right.](figure:point_to_pixel)

**1. From the world to the camera.** A rotation $R$ and a translation $t$ turn $X$ into **camera coordinates**: how far it is to the right of the camera, below it, and in front of it.

The rows of $R$ are the camera's three directions (right, down, forward), written in the world's axes. $t$ is the world's origin in camera coordinates; it is not the place of the camera. With the numbers of the figure:

$$
\begin{bmatrix} X_c \\ Y_c \\ Z_c \end{bmatrix} = R X + t = \begin{bmatrix} 0.8 & 0.6 & 0 \\ 0 & 0 & -1 \\ -0.6 & 0.8 & 0 \end{bmatrix} \begin{bmatrix} 2 \\ 4 \\ 0 \end{bmatrix} + \begin{bmatrix} -3 \\ 0.8 \\ 2 \end{bmatrix} = \begin{bmatrix} 1 \\ 0.8 \\ 4 \end{bmatrix}
$$

$Z_c$ is the **depth**. (*The Transpose Leads Back*, a later problem, finds the way back from the camera to the world.)

**2. Divide by the depth.** Put the **image plane** at distance 1 in front of the camera, and look at the scene from the side:

![Two posts of the same height. The far one (green) stands on $X$, twice as far away as the near one (purple). On the image plane it is half as tall: 0.2 against 0.4.](figure:from_the_side)

The small dark triangle and the large pale one have the same shape, so $y / 1 = Y_c / Z_c$. The same holds for $x$:

$$
x = \frac{X_c}{Z_c} \qquad y = \frac{Y_c}{Z_c}
$$

**3. From the image plane to pixels.** $(x, y)$ is measured from the point straight ahead, but a pixel $(u, v)$ is counted from the top left corner of the image. The **intrinsic matrix** $K$ leads from one to the other:

$$
K = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix} \qquad \begin{aligned} u &= f_x\, x + s\, y + c_x \\ v &= f_y\, y + c_y \end{aligned}
$$

- $f_x$ and $f_y$, the **focal lengths**: the pixels per unit of $x$ and of $y$. Zooming in makes them larger.
- $(c_x, c_y)$, the **principal point**: the pixel straight ahead.
- $s$, the **skew**: it moves each row sideways by $s\,y$ pixels. In real cameras it is nearly 0.

![One house, seen through the $K$ of the example below (dashed) and with one part of $K$ changed (green). The dots are principal points.](figure:numbers_of_k)

**All in one formula.** Multiply by $K$ first, and divide at the end:

$$
\begin{bmatrix} u' \\ v' \\ w' \end{bmatrix} = K (R X + t) \qquad (u, v) = \left(\frac{u'}{w'}, \frac{v'}{w'}\right)
$$

The last row of $K$ is $(0, 0, 1)$, so $w' = Z_c$: the third number keeps the depth until you divide by it. $(u', v', w')$ are **homogeneous coordinates** of the pixel. With the $K$ of the example, $X$ gives $(300, 240, 4)$, so the pixel $(75, 60)$.

## Task

```python
def solve(points: np.ndarray, K: np.ndarray, R: np.ndarray, t: np.ndarray) -> np.ndarray
```

- `points` has shape `(N, 3)`, $1 \le N \le 1\,000\,000$; `K`, `R` are `(3, 3)` (`R` is a rotation), `t` is `(3,)`.
- Every point lies in front of the camera ($w' > 0$).
- Return an `(N, 2)` array of pixel coordinates $(u, v)$, not rounded.

## Example

```python
K = np.array([[100, 0, 50], [0, 100, 40], [0, 0, 1]], float)
solve(np.array([[0, 0, 5], [1, 2, 10]], float), K, np.eye(3), np.zeros(3))
# [[50, 40], [60, 60]]
```

Here $R$ and $t$ change nothing. The second point has $x = 0.1$ and $y = 0.2$, so $u = 100 \cdot 0.1 + 50 = 60$ and $v = 100 \cdot 0.2 + 40 = 60$. The first lies straight ahead: it lands on the principal point.

## Note

With `points` stored as rows, $R X$ for all points at once is `points @ R.T`. The same rule holds for $K$. Be careful: `points @ R` runs as well, but it applies the opposite rotation, and the Example does not notice, because its $R$ is the identity. Test your code on the numbers of step 1. *Points as Rows* explains the transpose.
