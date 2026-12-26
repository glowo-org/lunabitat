---
title: Template Matching by SSD
subject: cv
rating: 1300
tags: [matching, correlation, fft]
similar: [conv2d-same, rectangle-sums]
skills: [template-matching, convolution-theorem, integral-images]
gist: Sum of squared differences between a template and the image at every valid position.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-6
samples: [0, 6]
assumes: [integral-images]
after_ac: [convolution-theorem]
---
**Template matching** finds a small patch in an image, say a button in a screenshot. Slide this **template** over the image and score every position; the best score is where the patch most likely is.

The simplest score is the **sum of squared differences** (SSD) between the template and the **window**, the part of the image under it. Smaller is better; 0 is an exact copy.

![The template (blue) tried at two places. The orange window fits badly; the green one almost fits, so its sum is small.](figure:two_places)

With the top-left pixel of template $T$ at row $y$, column $x$ of image $I$:

$$
\mathrm{ssd}[y, x] = \sum_{i < h,\ j < w} \left(I[y + i, x + j] - T[i, j]\right)^2
$$

for every position where the template fits entirely inside the image ("valid" positions). In the picture, $\mathrm{ssd}[0, 0] = 47$ and $\mathrm{ssd}[2, 3] = 3$.

## Task

```python
def solve(image: np.ndarray, template: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, `template` has shape `(h, w)` with $1 \le h \le H \le 512$, $1 \le w \le W \le 512$, values in $[0, 1]$. In the Example they are small whole numbers, and noise can push a value of the template just outside.
- Return an `(H − h + 1, W − w + 1)` array.

## Example

```python
image = np.array([[0, 1, 2], [3, 4, 5]], float)
template = np.array([[4, 5]], float)
solve(image, template)  # [[32, 18], [2, 0]]
```

## Note

Scoring each window alone is too slow: a 256×256 template on a 512×512 image takes over four billion squares.

Expand the square: $\sum (I - T)^2 = \sum I^2 - 2 \cdot \sum I \cdot T + \sum T^2$. The first term is a box sum ([integral image](concept:integral-images)), the last is a constant, and the middle one is a [cross-correlation](concept:convolution-2d), which the FFT computes for all positions at once ([convolution theorem](concept:convolution-theorem)).
