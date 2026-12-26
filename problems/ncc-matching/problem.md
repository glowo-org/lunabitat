---
title: Template Matching by ZNCC
subject: cv
rating: 1500
tags: [matching, correlation, fft]
similar: [template-ssd, ssim]
skills: [template-matching, integral-images, convolution-theorem]
assumes: [convolution-theorem]
gist: Zero-mean normalised cross-correlation of a template with every valid window of an image, 0 where either is flat.
composer: Fable 5.2
reviewer: Opus 5.6
tolerance: 1e-6
tl_factor: 40
samples: [0, 15]
---
The sum of squared differences (SSD, *Template Matching by SSD*) assumes that the object looks in the scene exactly as it does in the template $T$. Let a shadow fall on it, or the camera change its exposure, and its pixels become $a \cdot T + b$: SSD can now be large at the right place, and prefer a dull region that merely has the template's average brightness. **Zero-mean normalised cross-correlation** (ZNCC, OpenCV's `TM_CCOEFF_NORMED`) compares the pattern instead of the values: it subtracts from each side its own mean, then divides by the energy of both.

![The template and two windows. SSD picks the dull one, which only shares its mean; ZNCC picks the darker copy with less contrast.](figure:shadow_or_dull)

For a template $T$ of shape `(h, w)` and the window $P[i, j] = I[y + i, x + j]$ of the image at $(y, x)$:

$$
\mathrm{zncc}[y, x] = \frac{\sum (P[i, j] - \mu_P) \cdot (T[i, j] - \mu_T)}{\sqrt{\sum (P[i, j] - \mu_P)^2 \cdot \sum (T[i, j] - \mu_T)^2}}
$$

- Every sum runs over $i < h,\ j < w$. $\mu_T$ is the mean of the template and $\mu_P$ the mean of **this window**, not of the whole image.
- The score is the [correlation coefficient](concept:covariance-and-correlation) of the window and the template. It lies in $[-1, 1]$: 1 when the window is $a \cdot T + b$ with $a > 0$, whatever $a$ and $b$ are, and −1 when $a < 0$.
- **Flat**: when the window or the template is constant, there is no pattern to compare and the denominator is 0. The score is then defined as 0.

Compute the score at every position where the template fits entirely inside the image.

## Task

```python
def solve(image: np.ndarray, template: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, `template` has shape `(h, w)` with $1 \le h \le H \le 1024$, $1 \le w \le W \le 1024$, float64 values in $[0, 1]$.
- Return an `(H − h + 1, W − w + 1)` array of scores.
- In every test a window is either exactly constant or clearly not: $\sum (P - \mu_P)^2$ is 0 or at least 0.01. The same holds for the template.

## Judging

Every score must be within $10^{-6}$ of the reference.

## Example

```python
image = np.array([[0.1, 0.3, 0.5, 0.5],
                  [0.7, 0.7, 0.7, 0.3]])
template = np.array([[0.0, 0.5, 1.0]])
solve(image, template)
# [[1.0,  0.8660],
#  [0.0, -0.8660]]
```

`[0.1, 0.3, 0.5]` is $0.4 \cdot T + 0.1$, so it scores 1. `[0.7, 0.7, 0.7]` is flat: 0. `[0.7, 0.7, 0.3]` falls where the template rises: negative. For `[0.3, 0.5, 0.5]` the deviations are `[−2, 1, 1] / 15` against `[−0.5, 0, 0.5]`: $0.1 / \sqrt{2/75 \cdot 0.5} = 0.8660$.

## Note

- $\mu_P$ changes from one window to the next, which seems to rule out a single cross-correlation. Expand the numerator and look at what $\sum (T - \mu_T)$ is; then the FFT can give it at every position at once ([convolution theorem](concept:convolution-theorem)).
- $\sum (P - \mu_P)^2$ can be written with the window sums of $P$ and $P^2$ alone.
- That formula subtracts two nearly equal numbers, so [rounding](concept:float-precision) shows. On a constant window it gives a tiny residue of either sign instead of 0: a test `== 0` misses it, and the square root of a negative one is NaN. Compare with a threshold; any between $10^{-6}$ and $10^{-3}$ works for these tests. And stay in float64: in float32, the rounding error over a million pixels can be larger than a window's whole $\sum (P - \mu_P)^2$.
