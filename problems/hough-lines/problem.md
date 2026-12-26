---
title: Hough Line Accumulator
subject: bits-and-bobs
rating: 1600
tags: [features, lines, voting]
skills: [hough-transform, grouped-reductions]
assumes: [grouped-reductions]
gist: Build the (rho, theta) Hough vote accumulator of an edge map.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 0
samples: [0, 3]
---
The **Hough transform** finds lines by voting. An edge map marks edge pixels, but does not say which of them lie on one line. So each edge pixel votes for every line through it: pixels of one line all vote for that line, and it shows up as a peak in the vote table. A line with gaps, or in the middle of noise, still collects its votes.

Every line can be written in [normal form](concept:line-normal-form), $\rho = x \cos\theta + y \sin\theta$. For one pixel $(x, y)$, this gives one $\rho$ for each $\theta$: its votes lie on a curve.

![Each edge pixel on the left votes along the curve of its colour on the right. The curves of $A$, $B$ and $C$ meet at one point, the $\theta$ and $\rho$ of their line; the curve of $Q$ passes elsewhere.](figure:votes)

Build the vote table (the accumulator):

- $\theta_j = j \cdot \pi / \texttt{n\_theta}$ for $j = 0, \dots, \texttt{n\_theta} - 1$, computed as `np.arange(n_theta) * np.pi / n_theta`.
- $D = \left\lceil \sqrt{(H - 1)^2 + (W - 1)^2} \right\rceil$, and there are $2D + 1$ rho bins.
- Each edge pixel at column $x$, row $y$ adds one vote to bin $[\lfloor \rho + 0.5 \rfloor + D,\ j]$ for every $j$, where $\rho = x \cdot \cos(\theta_j) + y \cdot \sin(\theta_j)$ (computed in that order).

## Task

```python
def solve(edges: np.ndarray, n_theta: int) -> np.ndarray
```

- `edges` has shape `(H, W)`, dtype `bool`, $1 \le H, W \le 1024$, at most 50 000 edge pixels; $1 \le \texttt{n\_theta} \le 360$.
- Return a `(2D + 1, n_theta)` integer array of vote counts.

## Example

```python
edges = np.zeros((3, 3), bool); edges[:, 1] = True     # vertical line x = 1
acc = solve(edges, 2)                                  # θ = 0 and θ = π/2; D = 3
acc[:, 0]   # column θ = 0: all 3 votes at ρ = 1, i.e. row 1 + 3 = 4
acc[:, 1]   # column θ = π/2: one vote each at ρ = 0, 1, 2 (rows 3, 4, 5)
```

## Note

Compute $\rho$ for all edge pixels and all angles as one `(P, n_theta)` matrix, then [count the votes](concept:grouped-reductions) with `np.add.at` or a single `np.bincount` on flattened `(rho_bin, j)` indices.
