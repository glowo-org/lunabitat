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
A camera turns a place in the world into a pixel. Structure from motion, pose estimation and augmented reality all start from this step, and the model they use is the **pinhole camera**: light travels in straight lines, and every line goes through one point, the camera.

![Follow the dashed line from the point $X$, the front tip of the roof, to the camera. It crosses the image at the pixel $(u, v)$. Do this for every point of the house and you get its picture (green). The gray arrows $x_w$, $y_w$, $z_w$ are the axes of the world; $x$, $y$ and $z$ are the axes of the camera. The small triangle marks the top of the image.](figure:through_the_image)

You go from $X$ to $(u, v)$ in three steps.

**1. Into the camera's coordinates.** The point $X$ is given in world coordinates. But what matters for the picture is where the point is *as seen from the camera*. A rotation $R$ and a translation $t$ give you that:

$$
\begin{bmatrix} x \\ y \\ z \end{bmatrix} = R X + t
$$

Now $x$ says how far the point is to the right of the camera, $y$ how far below it, and $z$ how far in front of it. This $z$ is the **depth**. (*The Transpose Leads Back* looks closely at $R$ and $t$.)

**2. Divide by the depth.** Far things look small. To see why, look at the camera from the side:

![Two points at the same $y$, one twice as deep as the other. The thick black line is the image, at distance $f$ from the camera. The far point lands half as far from the $z$ axis: at 0.5 instead of 1.](figure:near_and_far)

Let $h$ be how far from the $z$ axis a point lands on the image. Take one point. The small triangle from the camera to the image and the big triangle from the camera to the point have the same shape, so their sides have the same ratio:

$$
\frac{h}{f} = \frac{y}{z} \qquad \text{so} \qquad h = f\,\frac{y}{z}
$$

In the picture, $h = 2 \cdot \frac{2}{4} = 1$ for the near point and $h = 2 \cdot \frac{2}{8} = 0.5$ for the far one. The same holds for $x$, seen from above. The distance $f$ is the **focal length**. Measure it in pixels, and $h$ comes out in pixels too.

**3. Count from the corner of the image.** So far you measure from the $z$ axis, but a pixel $(u, v)$ is counted from the top left corner of the image: $u$ to the right, $v$ down. The $z$ axis meets the image at the **principal point** $(c_x, c_y)$, so you add $c_x$ to get $u$ and $c_y$ to get $v$. All these numbers sit in one matrix, the **intrinsic matrix**:

$$
K = \begin{bmatrix} f_x & s & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}
$$

- $f_x$ and $f_y$ are the focal length, counted in pixel widths and in pixel heights. They are equal when pixels are square.
- $c_x$ and $c_y$ are the principal point.
- $s$ is the **skew**: it slants the picture sideways. It is close to 0 in most cameras, but do not leave it out here.

![One house, seen from one place, with three matrices $K$. The purple dot is the principal point. Middle: a focal length twice as long makes everything twice as far from the purple dot. Right: another principal point moves the whole picture.](figure:what_k_does)

**All together.** Multiply by $K$ first, and divide at the end:

$$
\begin{bmatrix} u' \\ v' \\ w' \end{bmatrix} = K (R X + t) \qquad (u, v) = \left(\frac{u'}{w'},\ \frac{v'}{w'}\right)
$$

Row by row, with $(x, y, z)$ from step 1:

$$
u' = f_x\,x + s\,y + c_x\,z \qquad v' = f_y\,y + c_y\,z \qquad w' = z
$$

Divide by $z$, and you get $u = f_x \frac{x}{z} + s\,\frac{y}{z} + c_x$ and $v = f_y \frac{y}{z} + c_y$: steps 2 and 3 at once. The three numbers $(u', v', w')$ are **homogeneous coordinates** of the pixel: multiply all three by the same number (not 0), and the pixel stays the same.

## Task

```python
def solve(points: np.ndarray, K: np.ndarray, R: np.ndarray, t: np.ndarray) -> np.ndarray
```

- `points` has shape `(N, 3)`, one world point $X$ per row, $1 \le N \le 1\,000\,000$; `K`, `R` are `(3, 3)` (`R` is a rotation), `t` is `(3,)`.
- Every point lies in front of the camera ($w' > 0$).
- Return an `(N, 2)` array of pixel coordinates $(u, v)$, one row per point, in the same order. Do not round them.

## Example

```python
K = np.array([[100, 0, 50], [0, 100, 40], [0, 0, 1]], float)
solve(np.array([[0, 0, 5], [1, 2, 10]], float), K, np.eye(3), np.zeros(3))
# [[50, 40], [60, 60]]
```

Here $R$ is the identity and $t$ is zero, so the world's axes are the camera's axes. The first point is straight ahead, so it lands on the principal point. The second gives $(u', v', w') = (600, 600, 10)$, and dividing by 10 gives the pixel $(60, 60)$.

## Note

A Python loop over a million points is too slow, so move all points with one matrix product. Take care: the formula has $X$ as a column, but `points` stores each $X$ as a row. $R X$ for all points at once is `points @ R.T`. With `points @ R` you get no error, only wrong pixels. *Points as Rows* explains where the transpose comes from.
