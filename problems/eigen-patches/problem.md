---
title: Eigen-Patches
subject: probability
rating: 1400
tags: [linear-algebra, pca]
similar: [fewer-numbers-per-point, a-few-layers-are-enough, response-curve-fit, the-shape-of-a-cloud, kmeans-colors]
skills: [principal-component-analysis]
gist: "Principal component analysis of a table of image patches, wide (up to 600 patches of 6144 pixels) or tall (up to 3000 patches of 256 pixels), at sizes where the definition is too slow: the variances of the first k components and their share of the whole, then new patches rebuilt from their k scores, with their mean squared error."
composer: Fable 5.2
reviewer: Opus 5.6
samples: [0, 1, 2]
tl_factor: 3
---
Cut a photo into small squares, its **patches**, and look at them one by one. Most of them show very little: a piece of wall, an edge between a dark side and a bright side, a spot. A patch of $64 \times 64$ pixels is 4096 numbers, but patches like these do not need 4096 numbers each.

Principal component analysis (PCA) learns from many patches what they share: the **mean patch**, and a few directions along which patches differ most from it. A direction has one number per pixel, so it is a patch too: an **eigen-patch**. A new patch, one that was not among them, is then described by a few **scores**, one number per eigen-patch.

![The mean patch plus three scores times three eigen-patches gives a blurred copy of a new patch: 3 numbers in the place of 1024. More eigen-patches make the copy sharper. In an eigen-patch, mid-grey is 0, brighter is positive and darker is negative. Each eigen-patch has the length 1, so its entries are small.](figure:patch_from_scores)

The best-known example is faces. The directions of a table of face photos are called **eigenfaces** (Turk and Pentland, 1991), and a new face is recognised by its scores.

In *Fewer Numbers per Point* you did all of this by hand, for a few points with two or three coordinates. The definitions have not changed. But now a point is a patch with thousands of coordinates, and what worked by hand is far too slow at this size. Here you write code that is fast enough: it learns a few patterns from many patches, and describes new patches with them.

You also need the [singular value decomposition](concept:svd), as in *A Few Layers Are Enough*.

## What is asked

Write the patches to learn from as a table $X$ with one patch per row. It has $N$ rows and $D$ columns, one column per pixel: the pixels of a patch are read row by row.

- The **mean patch** $\mu$ holds the mean of every column of $X$. Subtract $\mu$ from every row, and you have the **centred** table $X_c$.
- The [covariance matrix](concept:covariance-and-correlation) of the patches is $C = \frac{1}{N} X_c^\top X_c$. It has $D$ rows and $D$ columns. Divide by $N$, never by $N - 1$.
- The **components** $q_1, q_2, \dots$ are the principal directions of the patches: the eigenvectors of $C$, of length 1, in the order of falling eigenvalues $\lambda_1 \ge \lambda_2 \ge \dots$ The eigenvalue $\lambda_i$ is the **variance** of the patches along $q_i$.
- The **share** of the first $k$ components is the part of the whole variance that they hold, $(\lambda_1 + \dots + \lambda_k) / (\lambda_1 + \dots + \lambda_D)$.

Then comes a **new patch** $y$. It has the same $D$ pixels, and it need not be a row of $X$:

- Its score on $q_i$ is $z_i = q_i \cdot (y - \mu)$, with the mean patch of $X$.
- It is **rebuilt** from its first $k$ scores as $\hat y = \mu + z_1 q_1 + \dots + z_k q_k$.
- Its **error** is the distance from $y$ to $\hat y$. The **mean squared error** of several new patches is the mean of their squared errors.

If $q_i$ is an eigenvector of length 1, so is $-q_i$. Take either: the score changes its sign too, and $\hat y$ stays the same.

## Why the definition is not the method

Count what the definition builds for $N = 600$ patches of $64 \times 64$ pixels. $C$ has $4096 \cdot 4096$ entries, nearly 17 million: seven times as many as the table it is made from. Then `np.linalg.eigh` finds all 4096 eigenvectors, although only 16 are asked for, and its work grows with $D^3$. That takes several seconds, more than ten times as long as the reference solution needs for the whole test.

Yet this table has only 600 rows. Everything that is asked about it can be found without an array of 4096 rows and 4096 columns. Finding out how is the problem.

## Task

```python
def solve(X: np.ndarray, Y: np.ndarray, k: int) -> np.ndarray
```

- `X` is a uint8 array of shape `(N, D)`: the patches to learn from, one per row, grey levels from 0 to 255. $2 \le N \le 3000$ and $1 \le D \le 6144$. Some tables are tall, $N > D$, and some are wide, $N < D$. A table with more than 600 patches has at most 256 pixels per patch.
- `Y` is a uint8 array of shape `(M, D)`: the new patches, one per row, $1 \le M \le 16$.
- `k` is the number of components to keep: $1 \le k \le 16$ and $k \le \min(N - 1, D)$. In every test the first $k$ variances are positive, and $\lambda_k$ is at least 2% larger than $\lambda_{k+1}$, so the rebuilt patches are well defined.
- Return a float64 array of shape `(k + 1 + M * D + 1,)`, that is `np.concatenate([variances, [share], rebuilt.ravel(), [error]])`:
  - `variances`, of shape `(k,)`: $\lambda_1, \dots, \lambda_k$;
  - `share`: one number, the share of these $k$ components;
  - `rebuilt`, of shape `(M, D)`: row $i$ is the new patch `Y[i]` rebuilt from its $k$ scores, not rounded and not clipped to grey levels;
  - `error`: one number, the mean squared error of the $M$ new patches.
- Do the arithmetic in float64. Solutions run with numpy alone.
- The largest tests check the time limit. The largest wide tables have 600 patches of 6144 pixels, the largest tall one has 3000 patches of 256 pixels. The memory limit is 1024 MB.

## Judging

Every number of your array must be within $10^{-6} \cdot \max(1, |v|)$ of the reference value $v$.

## Example

```python
X = np.array([[80, 20], [20, 100], [70, 75], [30, 45]], np.uint8)   # 4 patches of 2 pixels
Y = np.array([[60, 90], [50, 10]], np.uint8)                        # 2 new patches
solve(X, Y, 1)
# [1250.  0.8  39.2  74.4  74.  28.  788.]
#  variance, share, two rebuilt patches, error
```

This table is small enough for the definition. The mean patch is $(50, 60)$, and the centred patches are $(30, -40)$, $(-30, 40)$, $(20, 15)$ and $(-20, -15)$. So

$$
C = \frac{1}{4} \begin{bmatrix} 2600 & -1800 \\ -1800 & 3650 \end{bmatrix} = \begin{bmatrix} 650 & -450 \\ -450 & 912.5 \end{bmatrix}
$$

Its eigenvalues are $1250$ and $312.5$, so the share of the first component is $1250 / 1562.5 = 0.8$. An eigenvector of length 1 for $1250$ is $q_1 = (-0.6, 0.8)$.

Seen from the mean patch, the first new patch is $(10, 30)$. Its score is $-0.6 \cdot 10 + 0.8 \cdot 30 = 18$, so it comes back as $(50, 60) + 18\,(-0.6, 0.8) = (39.2, 74.4)$. That is $26$ away from $(60, 90)$. The second new patch has the score $-40$ and comes back as $(74, 28)$, which is $30$ away from $(50, 10)$. The mean squared error is $(26^2 + 30^2) / 2 = 788$.

The second sample is a tall table, 300 patches of $16 \times 16$ pixels. The third is a wide one, 120 patches of $32 \times 32$. Their pictures show the mean patch, the first components drawn as patches, and the new patches above what comes back of them.

## Note

- **Old patches and new ones.** For the patches of $X$ themselves, the mean squared error is exactly the sum of the variances that were dropped, as in *Fewer Numbers per Point*: the components were fitted to them. For new patches it is another number, and it has to be measured.
- **In scikit-learn**, which is not installed here: after `pca = PCA(k, svd_solver="full").fit(X)`, the share is the sum of `pca.explained_variance_ratio_`, and `rebuilt` is `pca.inverse_transform(pca.transform(Y))`.
