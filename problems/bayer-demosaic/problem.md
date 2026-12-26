---
title: Bilinear Bayer Demosaicing
subject: bits-and-bobs
rating: 1500
tags: [color, camera, interpolation]
similar: [conv2d-same]
skills: [demosaicing, normalized-convolution]
gist: Rebuild an RGB image from an RGGB Bayer mosaic by weighted averaging of each colour's measured neighbours.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-6
samples: [0, 6]
---
A camera sensor measures one colour per pixel, through a **Bayer** filter. **Demosaicing** fills in the two missing colours at every pixel; the bilinear version averages the nearest pixels that measured them. Which neighbours those are depends on the pixel, and at the borders some do not exist. One formula covers every case: filter the measured values, filter the mask that says where they were measured, and divide the first by the second. This is **normalized convolution**.

The mosaic uses the **RGGB** pattern: red at (even row, even column), blue at (odd row, odd column), green elsewhere.

For each channel $c$, let $\texttt{mask}_c$ be 1 where the sensor measured $c$, and 0 elsewhere. With the kernel `K = [[1, 2, 1], [2, 4, 2], [1, 2, 1]]`:

$$
\texttt{out}_c = \begin{cases} \dfrac{\operatorname{corr}(\texttt{mosaic} \cdot \texttt{mask}_c,\ K)}{\operatorname{corr}(\texttt{mask}_c,\ K)} & \text{where } \texttt{mask}_c \text{ is } 0 \\[2ex] \texttt{mosaic} & \text{where } \texttt{mask}_c \text{ is } 1 \end{cases}
$$

Here $\operatorname{corr}$ is the 3×3 [cross-correlation](concept:convolution-2d) with zero padding outside the image, and $\cdot$ multiplies pixel by pixel. The top is the weighted sum of the measured neighbours, the bottom the sum of their weights.

![Green is missing at the red pixels in the middle of the windows $A$ and $B$. Only the weights that fall on a measured green count: they add up to 8 in $A$, and to 4 in $B$, at the corner.](figure:missing_green)

## Task

```python
def solve(mosaic: np.ndarray) -> np.ndarray
```

- `mosaic` has shape `(H, W)`, values in $[0, 1]$, $H$ and $W$ even, $2 \le H, W \le 2048$.
- Return an `(H, W, 3)` RGB image.

## Example

```python
mosaic = np.array([[0.8, 0.5], [0.5, 0.2]])
solve(mosaic)[0, 0]   # [0.8, 0.5, 0.2]: red measured, green and blue from neighbours
```

## Note

Dividing by $\operatorname{corr}(\texttt{mask}_c, K)$ is what makes the borders work: near the edge fewer neighbours exist, and the weights renormalise by themselves. Divide by 8 in the window $B$ too, and green comes out half as bright as it should.
