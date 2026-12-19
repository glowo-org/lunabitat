---
title: Template Matching by SSD
tier: 1
rating: 1300
tags: [matching, correlation, fft]
similar: [conv2d-same, rectangle-sums]
skills: [template-matching, convolution-theorem, integral-image]
gist: Sum of squared differences between a template and the image at every valid position.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-6
samples: [0, 6]
---
Where is the button on a screenshot, or the chip on a circuit board? **Template matching** searches with a small picture of the thing, the **template**: lay it on the image, score the fit, move it by one pixel, score again.

![One score for each place of the template; the darker, the better the fit. Purple: the first place, with its sum written out. Green: an exact fit.](figure:slide)

The score is the **sum of squared differences** (SSD): subtract the template from the pixels under it (the **window**), square, and add up. An exact fit scores 0; in a photo no fit is exact, and the lowest score is the best guess. Put the top left pixel of the template on row $y$, column $x$ of the image $I$, and call $i$, $j$ the row and column inside the template $T$. Then:

$$
\mathrm{ssd}[y, x] = \sum_{i < h,\ j < w} \left(I[y + i, x + j] - T[i, j]\right)^2
$$

**Only where the whole template fits.** A place where part of the template would hang outside the image gets no score. In the figure, a template 2 wide on an image 5 wide has $5 - 2 + 1 = 4$ places in a row.

## Task

```python
def solve(image: np.ndarray, template: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, `template` has shape `(h, w)` with $1 \le h \le H \le 512$, $1 \le w \le W \le 512$, values in $[0, 1]$.
- Return an `(H − h + 1, W − w + 1)` array.

## Example

```python
image = np.array([[0, 1, 2], [3, 4, 5]], float)
template = np.array([[4, 5]], float)
solve(image, template)  # [[32, 18], [2, 0]]
```

The first score is $(0 - 4)^2 + (1 - 5)^2 = 32$. The last is 0: the template lies on an exact copy of itself. (The numbers go past 1 only to be easy to follow by hand.)

## Note

**A loop over the places** works on small images, and is a good check for your fast version. But a 256×256 template on a 512×512 image has $257 \cdot 257 = 66\,049$ places with $65\,536$ pixels each: about 4.3 billion squares, too slow even without a Python loop.

**Split the score.** Since $(I - T)^2 = I^2 - 2 \cdot I \cdot T + T^2$, every score is made of three sums:

![Each sum runs over the window. Follow the purple place: $6 - 2 \cdot 11 + 46 = 30$, as before.](figure:three_sums)

The sum of $I^2$ is the sum of a rectangle of the squared image: an **integral image** gives it with four lookups, as in *Rectangle Sums*. The sum of $T^2$ is the same everywhere. The sum of $I \cdot T$ is the **cross-correlation**, the slow part.

**The FFT gives it at all places at once.** `np.fft.fft2` turns an array into its **spectrum**, an array of complex numbers with the same shape, and `np.fft.ifft2` turns it back. The **convolution theorem** says: to slide one array over another and add up the products at every place, multiply their spectra entry by entry and turn the result back. You can use it without knowing why it is true, but you need to know three things:

- The two spectra need the same shape. Fill the template with zeros, below and on the right, up to the size of the image.
- The plain product slides the template flipped, upside down and left to right. To slide it unflipped, take the complex conjugate (`np.conj`) of the template's spectrum before you multiply. Entry $[y, x]$ of the result is then the sum for the window with its top left pixel at $[y, x]$. Keep the real part; the rest is rounding.
- The FFT wraps around: a window that leaves the image on the right comes back in on the left, and the same from bottom to top. This spoils only the last $h - 1$ rows and $w - 1$ columns, where the template does not fit. Cut them off.

![Left: a window that starts in the last column. Right: its sum is the outlined one. Red: the places to cut off. The others are the cross-correlation from above.](figure:wrap_around)
