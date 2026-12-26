---
title: Homography from Point Matches
subject: cv
rating: 1600
tags: [geometry, homography, linear-algebra, svd]
skills: [homography-estimation, homogeneous-least-squares, homogeneous-coordinates]
assumes: [homogeneous-least-squares, homogeneous-coordinates]
gist: Estimate a homography from 4 to 500 noisy point matches with the normalised DLT.
composer: Opus 5.5
reviewer: Opus 5.6
tables: [src, dst, expected]
samples: [0, 1]
---
A **homography** is a 3×3 matrix $H$ that maps points of one plane to another seen from a different viewpoint: a document photographed at an angle, a football pitch seen from the stands, two photos stitched into a panorama. A few matched points are enough to find it: every match gives two linear equations in the nine entries of $H$, and the best entries for all matches together are one singular vector.

In [homogeneous coordinates](concept:homogeneous-coordinates), $[x', y', w']^\top = H\,[x, y, 1]^\top$, and the image point is $(x'/w', y'/w')$.

![Four matches, from a photo of a sheet to the flat sheet. The blue lines are parallel on the sheet and converge in the photo.](figure:four_matches)

Given $N \ge 4$ matched points $\texttt{src}[i] \to \texttt{dst}[i]$, estimate $H$ with the **normalised Direct Linear Transform** (DLT):

1. **Normalise** `src` and `dst`, each on its own (Hartley normalisation): move the centroid of the points to the origin, then scale them so that their mean distance to it is $\sqrt{2}$. In raw pixels, the entries of $A$ below run from 1 into the millions: when the matches lie close together, far from $(0, 0)$, a little noise can make $H$ very wrong.
2. **Stack** the two equations of every match into a $2N \times 9$ matrix $A$.
3. **Solve** $A h = 0$ [as well as possible](concept:homogeneous-least-squares): $h$, the 9 entries of $H$, is the unit vector minimising $\lVert A h \rVert$ (the right singular vector of the smallest singular value).

## Task

```python
def solve(src: np.ndarray, dst: np.ndarray) -> np.ndarray
```

- `src`, `dst` have shape `(N, 2)`, $4 \le N \le 500$, coordinates up to a few thousand pixels. Some tests add small noise to `dst`. No three of the first four points are collinear.
- Return a `(3, 3)` array, scaled so that `H[2, 2] = 1`.

## Judging

Your $H$ is accepted if its reprojection RMSE on the given matches, $\sqrt{\operatorname{mean} \lVert \operatorname{project}(H, \texttt{src}) - \texttt{dst} \rVert^2}$, is at most $1.01 \times$ that of the reference solution plus $10^{-6}$ pixels, and `H[2, 2] = 1` within $10^{-6}$.

## Example

```python
src = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
dst = np.array([[0, 0], [2, 0], [2, 2], [0, 2]], float)
solve(src, dst)  # [[2, 0, 0], [0, 2, 0], [0, 0, 1]]
```

## Note

- The $h$ of step 3 belongs to the normalised points. Which $H$ maps the original ones?
- An affine transform (6 parameters) cannot represent perspective: parallel lines stay parallel. Which entries of $H$ make lines converge?
