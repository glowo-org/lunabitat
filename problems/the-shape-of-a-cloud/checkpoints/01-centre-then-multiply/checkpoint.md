---
title: Centre, then multiply
kind: answer
fields: [mean, C]
label_mean: "The mean $\mu$ of your {{ n }} keypoints: its $x$ in the top box, its $y$ in the bottom box"
label_C: "The covariance matrix $C = \frac{1}{ {{ n }} } X^\top X$ of your keypoints, with $X$ the centred table"
---
Here are the keypoints that the tracker matched on the object in one frame: a table $P$ with one point per row.

$$
P = {{ P | tex }}
$$

![Your {{ n }} keypoints in the image, with $y$ down.](figure:keypoints)

Two steps turn the table into the five numbers.

**Centre.** The **mean** $\mu = (\mu_x, \mu_y)$ of the cloud is the mean of each column of $P$: the mean of all the $x$, and the mean of all the $y$. Subtract $\mu$ from every row of $P$. The new table $X$ is the **centred** table: each row is a point as seen from the mean.

**Multiply.** For a cloud of $N$ points, the **covariance matrix** is

$$
C = \frac{1}{N}\, X^\top X
$$

$X^\top X$ is the product of *Points as Rows*: the transpose of the table, times the table.

For example, the three points $(0, 0)$, $(2, 1)$ and $(4, 5)$ have the mean $(2, 2)$, and

$$
X = \begin{bmatrix} -2 & -2 \\ 0 & -1 \\ 2 & 3 \end{bmatrix} \qquad X^\top X = \begin{bmatrix} 8 & 10 \\ 10 & 14 \end{bmatrix} \qquad C = \frac{1}{3} \begin{bmatrix} 8 & 10 \\ 10 & 14 \end{bmatrix}
$$

## Task

Find the mean $\mu$ and the covariance matrix $C$ of your {{ n }} keypoints.

## What to submit

- $\mu$: its $x$ in the top box and its $y$ in the bottom box.
- $C$: two rows of two boxes. Divide by $N = {{ n }}$.

The mean and all entries of $C$ are whole for your cloud, and they must be exact.
