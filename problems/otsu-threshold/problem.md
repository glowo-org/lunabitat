---
title: Otsu's Threshold
subject: bits-and-bobs
rating: 1300
tags: [segmentation, histogram, thresholding]
similar: [histogram-equalization]
skills: [otsu-threshold]
gist: "Otsu's threshold of a uint8 image: the one maximising between-class variance."
composer: Opus 5.5
reviewer: Opus 5.6
samples: [0, 8]
---
To separate objects from background with one global threshold, **Otsu's method** picks the threshold that makes the two classes as distinct as possible. You do not choose a number: the image's [histogram](concept:histograms-and-tone-curves) decides, so the same code works on a dark image and on a bright one.

For a threshold $t$, class 0 is the pixels with value $\le t$ and class 1 the rest. With $\omega_0, \omega_1$ the fractions of pixels in each class and $\mu_0, \mu_1$ their mean values, the between-class variance is

$$
\sigma_b^2(t) = \omega_0 \cdot \omega_1 \cdot (\mu_0 - \mu_1)^2
$$

(0 if either class is empty). Return a $t$ in $[0, 255]$ that maximises $\sigma_b^2(t)$.

![A histogram with two hills, and $\sigma_b^2(t)$ for every $t$ under it. The curve is highest at the threshold between the hills. The triangles are the two means.](figure:two_hills)

## Task

```python
def solve(image: np.ndarray) -> int
```

- `image` has shape `(H, W)`, dtype `uint8`, $1 \le H, W \le 2048$.
- Return an integer threshold.

## Judging

Any $t$ whose $\sigma_b^2(t)$ is within a relative $10^{-9}$ of the maximum is accepted, so ties may be broken either way.

## Example

```python
image = np.array([[10, 10, 200, 200]], np.uint8)
solve(image)  # any t in [10, 199] gives the maximum; 10 is a fine answer
```

## Note

Going through all the pixels again for each of the 256 thresholds is too slow. The histogram is enough to compute every $\sigma_b^2(t)$.
