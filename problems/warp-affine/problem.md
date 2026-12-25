---
title: Affine Warp
subject: cv
rating: 1500
tags: [geometry, interpolation, resampling]
similar: [bilinear-resize, homography-dlt]
skills: [affine-transform, inverse-mapping, bilinear-interpolation]
gist: Warp an image with a 2x3 affine matrix by inverse mapping and bilinear interpolation, zero outside.
composer: Opus 5.5
tolerance: 1e-6
samples: [0, 6]
---
Rotate, scale, shear or shift an image: each of these is one 2×3 matrix $M$, applied to the position of every pixel. Augmenting a training set, aligning two photos and straightening a scanned page all do this.

![The letter F on the left goes through $M$ and comes out sheared, turned and moved on the right. One step right in the input (blue) becomes $a_1$, one step down (orange) becomes $a_2$, and pixel $(0, 0)$ lands on $t$ (purple).](figure:roles_of_m)

**Coordinates.** A position in an image is $(x, y)$: $x$ is the column, counted to the right, and $y$ is the row, counted down. Pixel centres sit at whole numbers, so `image[y, x]` is the value at the point $(x, y)$.

**The matrix.** Write $M = [\,A \mid t\,]$: $A$ is the 2×2 block on the left, and $t$ is the last column. $M$ sends a point $(x, y)$ of the input to the point $(x', y')$ of the output:

$$
\begin{bmatrix} x' \\ y' \end{bmatrix} = M \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = A \begin{bmatrix} x \\ y \end{bmatrix} + t
$$

The block $A$ turns, scales and shears the grid. Its first column $a_1$ is where one step to the right goes, and its second column $a_2$ is where one step down goes. The column $t$ shifts everything: the point $(0, 0)$ lands on $t$. If this is new to you, *Where the Basis Lands* and *Rotation, Scale, Shear, Mirror* show it step by step.

The output has the same size as the input, `(H, W)`.

**Pull back, do not push.** The first idea is to take each input pixel, send it through $M$, and write its value where it lands. This leaves holes. When the image grows or turns, the landing points fall between the output pixels, and some output pixels get nothing.

So go the other way. For each output pixel $(x', y')$, ask where it comes from: its **source** $(x, y)$, found with the inverse map $M^{-1}$. Every output pixel has exactly one source, so nothing is left empty. This is **inverse mapping**, and image libraries warp this way.

![Left, forward: blue dots are input pixel centres pushed through $M$, and each fills the output pixel it lands in (pale blue); red output pixels get no value. Right, inverse: every output pixel of the warped image, pulled back through $M^{-1}$, gives one green point in the input.](figure:forward_and_inverse)

**Reading between pixels.** A source is rarely a pixel centre. It falls between four input pixels, and you mix their values by **bilinear interpolation**, as in *Bilinear Resize*. Let $I$ be the input image, $I[y, x]$ = `image[y, x]`, and

$$
x_0 = \lfloor x \rfloor, \qquad x_1 = \min(x_0 + 1,\ W - 1), \qquad f_x = x - x_0
$$

and the same for $y$, with $H$ in place of $W$. The output value is

$$
(1 - f_y)(1 - f_x)\, I[y_0, x_0] + (1 - f_y)\, f_x\, I[y_0, x_1] + f_y (1 - f_x)\, I[y_1, x_0] + f_y f_x\, I[y_1, x_1]
$$

Each weight is an area. The source cuts the square between the four pixels into four rectangles, and each pixel gets the area of the rectangle across from it. So the nearer pixel gets the bigger share, and the four shares add up to 1. For example, with $f_x = 0.25$ and $f_y = 0$, the value is $0.75\, I[y_0, x_0] + 0.25\, I[y_0, x_1]$.

![The source $(x, y)$ (green) and the four pixels around it. Each pixel's weight is the rectangle of its own colour, on the far side of the source.](figure:bilinear_weights)

**Outside the input.** If $x < 0$, $x > W - 1$, $y < 0$ or $y > H - 1$, the output pixel is 0. Notice that the limits are the outer pixel *centres*, not the outer edges of the pixels: a source in the outer half of an edge pixel is already outside. A source exactly on the last column, $x = W - 1$, is inside. There $x_1 = \min(W, W - 1) = x_0$ and $f_x = 0$, so only that column counts. The last row works the same way.

![A 4×3 input. Sources in the dashed rectangle through the outer pixel centres (green) get a value; the red ones give 0, even the two that still lie on a pixel.](figure:inside_or_not)

## Task

```python
def solve(image: np.ndarray, M: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, values in $[0, 1]$, $1 \le H, W \le 1024$; `M` is `(2, 3)` and invertible.
- Return the `(H, W)` warped image.

## Example

```python
image = np.arange(9, dtype=float).reshape(3, 3)
M = np.array([[1, 0, 1], [0, 1, 0]], float)     # shift right by one pixel
solve(image, M)
# [[0, 0, 1],
#  [0, 3, 4],
#  [0, 6, 7]]
```

Here $A$ is the identity and $t = (1, 0)$. The output pixel at $x' = 0$ comes from $x = -1$, outside the input, so the first column is 0. (The example uses the values 0 to 8 to be easy to read; any values work.)

## Note

To get $M^{-1}$, add the row $[0, 0, 1]$ under $M$ to make it 3×3, and invert that; the first two rows of the result are the inverse map. *Undoing a Warp* does this by hand. Compute the sources of all output pixels at once: `np.meshgrid` gives every $x'$ and every $y'$ as two arrays.

OpenCV works the same way: `cv2.warpAffine` takes the forward $M$ and inverts it itself, unless you pass the flag `WARP_INVERSE_MAP` to say that you give it $M^{-1}$ already.
