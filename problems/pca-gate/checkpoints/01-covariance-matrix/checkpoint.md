---
title: "Covariance matrix: where the cluster is, and how it is spread"
kind: answer
skills: [covariance-matrix]
fields: [mean, C]
label_mean: "The mean $\mu$ of your {{ n }} samples: its $a$ in the top box, its $b$ in the bottom box"
label_C: "The covariance matrix $C$ of your {{ n }} samples: the variance of $a$ at the top left, the variance of $b$ at the bottom right. A fraction is typed as it is, for example `47/5`"
---
The tracker took {{ n }} samples of the object. Here is their chroma, one sample per row:

$$
P = {{ P | tex }}
$$

![Your {{ n }} samples in the chroma plane, each drawn in its own colour, all at the same brightness.](figure:samples)

The **mean** $\mu$ of the samples is the mean of each column of $P$: it says where the cluster is.

The **covariance matrix** $C$ of the samples says how the cluster is spread. It has two rows and two columns: the variance of the $a$ of the samples at the top left, the variance of their $b$ at the bottom right, and the covariance of $a$ and $b$ in the other two places.

## What to submit

- $\mu$: its $a$ in the top box and its $b$ in the bottom box.
- $C$: two rows of two boxes. Every entry must be exact. Type a fraction as it is, for example `47/5`.
