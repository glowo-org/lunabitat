---
title: Structural Similarity (SSIM)
subject: bits-and-bobs
rating: 1400
tags: [metrics, quality, filtering]
similar: [box-filter]
skills: [structural-similarity, local-statistics]
gist: Mean SSIM of two images over every valid 7x7 uniform window.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-6
samples: [0, 7]
---
**Mean squared error** (MSE) says two images differ but not *how*: a photo made brighter, blurred or noisy can have the same MSE each time, and look very different. **SSIM** agrees with human judgement much better. It looks at both images through a small window and compares three things there:

- the **brightness**: the two means;
- the **contrast**: the two [variances](concept:variance);
- the **structure**: whether the two images rise and fall together, their [covariance](concept:covariance-and-correlation).

It is 1 for two equal images, and the standard quality metric for denoising, compression and super-resolution.

![Three copies with the same MSE. The brighter one keeps the structure, blur softens it, and noise adds its own, even in the flat sky.](figure:same_error)

Use a $7 \times 7$ **uniform** window (every pixel counts the same) at every valid position (the window fully inside the image). For each window, with $x$ and $y$ the 49 pixels of the two images:

$$
\mu_x, \mu_y = \text{means} \qquad \sigma_x^2, \sigma_y^2 = \text{population variances (divide by 49)}
$$

$$
\sigma_{xy} = \text{population covariance}
$$

$$
C_1 = (0.01 \cdot L)^2, \quad C_2 = (0.03 \cdot L)^2, \quad L = 1 \ \text{(pixel values are in } [0, 1]\text{)}
$$

$$
\mathrm{ssim} = \frac{(2 \mu_x \mu_y + C_1)(2 \sigma_{xy} + C_2)}{(\mu_x^2 + \mu_y^2 + C_1)(\sigma_x^2 + \sigma_y^2 + C_2)}
$$

The factors with $C_1$ compare the brightness, those with $C_2$ the contrast and the structure.

Return the mean of $\mathrm{ssim}$ over all valid windows.

## Task

```python
def solve(a: np.ndarray, b: np.ndarray) -> float
```

- `a` and `b` have the same shape `(H, W)`, values in $[0, 1]$, $7 \le H, W \le 1024$.
- Return a single number.

## Example

```python
a = np.random.default_rng(0).uniform(0, 1, (16, 16))
solve(a, a)        # 1.0
solve(a, 1 - a)    # strongly negative: the structure is inverted
```

## Note

Every term is a local mean of something ($x$, $y$, $x^2$, $y^2$, $x \cdot y$), and each local mean is a box filter: five integral images and you are done.
