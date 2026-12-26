---
title: Robust Line Fitting
subject: cv
rating: 1400
tags: [pipeline, ransac, robust-estimation, geometry]
similar: [hough-lines]
skills: [ransac, homogeneous-least-squares]
gist: Fit a line to 2D points of which 30 to 60% are outliers, within 1 degree.
composer: Opus 5.5
reviewer: Opus 5.6
tables: [points]
samples: [0]
---
[Least squares](concept:least-squares) uses every point, so a single far-away outlier can wreck its line. **RANSAC** does the opposite: draw a line through just two random points and count how many of the others agree with it, that is, lie close to it. So small a sample often enough holds no outlier. Repeat many times, keep the line with the most agreement, then refine it on the points that agreed.

The count is what tells a good sample from a bad one. The outliers have no line in common: a pair with an outlier in it almost always gives a line that few other points agree with.

![The gray outliers pull the least-squares line away. The line through the two purple points has the most agreement: every green point lies close to it.](figure:two_fits)

You get 2D points. Between 40% and 70% of them lie close to one line (noise of about half a unit); the rest are scattered uniformly over the square $[0, 100]^2$. Find the line.

Return it as $(a, b, c)$ with $a^2 + b^2 = 1$, meaning the line $a \cdot x + b \cdot y + c = 0$. The sign of the triple does not matter.

## Task

```python
def solve(points: np.ndarray) -> np.ndarray
```

- `points` has shape `(N, 2)`, $50 \le N \le 5000$, coordinates $(x, y)$ in $[0, 100]$, or just outside because of the noise.
- Return a `(3,)` array.

## Judging

Accepted if the angle between your line and the true one is under 1°, and the true line's point nearest to $(50, 50)$ is within 1 unit of your line.

## Note

Refit the points that agreed (the **inliers**) with **total** least squares, the line through their mean along their [principal direction](concept:principal-direction), rather than with $y = mx + q$, which cannot represent vertical lines.
