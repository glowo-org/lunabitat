---
title: Find the Shift
subject: bits-and-bobs
rating: 1300
tags: [pipeline, registration, fft, correlation]
similar: [template-ssd]
skills: [phase-correlation]
gist: Recover the exact integer translation between two noisy shifted images.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 0
samples: [0, 7]
---
Two photos of the same scene were taken a moment apart and the camera moved a little. Before you can stitch, stabilise or compare them, you need the translation between them. **Phase correlation** finds it by scoring every shift at once.

`b` is `a` shifted by an integer offset, plus noise: $b[y, x] \approx a[y + d_y, x + d_x]$ wherever both are inside the image. Find $(d_y, d_x)$.

A shift leaves the strength of every wave in the image's [Fourier transform](concept:discrete-fourier-transform) alone and only turns its phase. So divide out the strengths and compare phases:

$$
r = F^{-1}\!\left(\frac{F_a \cdot \overline{F_b}}{|F_a \cdot \overline{F_b}|}\right)
$$

$F_a$ and $F_b$ are the transforms of `a` and `b`, $F^{-1}$ the inverse transform. The bar is the complex conjugate: it flips the phase, so the product holds the difference of the two. The fraction, the **normalised cross-power spectrum**, keeps only that. The map $r$ has one sharp peak, at the shift; noise and borders only add a faint grain.

![From $a$ to $b$ the moon moves 8 rows up and 14 columns right, so $(d_y, d_x) = (8, -14)$. The peak stands at row $8$ and, wrapped around, column $80 - 14 = 66$.](figure:peak)

## Task

```python
def solve(a: np.ndarray, b: np.ndarray) -> np.ndarray
```

- `a`, `b` have the same shape `(H, W)`, values in $[0, 1]$, $64 \le H, W \le 1024$.
- $|d_y| \le H / 4$ and $|d_x| \le W / 4$.
- Return $[d_y, d_x]$ as integers; it must be exact.

## Example

```python
big = np.random.default_rng(0).uniform(0, 1, (80, 80))
a, b = big[10:74, 10:74], big[13:77, 5:69]
solve(a, b)   # [3, -5]
```

## Note

- With the bar on $F_a$ instead, both signs flip.
- The FFT wraps around: a peak at row $H - 3$ means $d_y = -3$; columns likewise.
