---
title: "Whitening: how far is a colour from the cluster?"
kind: answer
skills: [whitening]
fields: [W, m2]
label_W: "The symmetric whitening matrix $W = C^{-1/2}$ of the cluster with $C = {{ sh.C }}$, which turns nothing. A fraction is typed as it is, for example `47/5`"
label_m2: "The squared Mahalanobis distances from the cluster: $d_M(g)^2$ for $g = ({{ g | join(', ') }})$ in the top box, $d_M(h)^2$ for $h = ({{ h | join(', ') }})$ in the bottom box"
---
The same cluster once more:

$$
\mu = {{ sh.mean }} \qquad C = {{ sh.C }}
$$

A new frame arrives, and the tracker must say which of its pixels show the object. Two of them have the chroma

$$
g = {{ g | tex }} \qquad h = {{ h | tex }}
$$

![Your samples with their mean $\mu$, and the two pixels of the new frame (the squares).](figure:two_pixels)

**Whitening** moves every colour $p$ to $z = W(p - \mu)$, so that the samples have the variance 1 along every direction. Your $W$ is the **symmetric whitening matrix** $C^{-1/2}$, which turns nothing: a step along a principal direction of the cluster keeps its direction, and only its length changes.

The **ellipse of the cluster** lies around $\mu$. Its half-axes lie along the directions of the largest and of the smallest variance, and each is one standard deviation long. Let both half-axes grow by the same factor until the ellipse passes through a colour $p$. This factor is the **Mahalanobis distance** $d_M(p)$ from the cluster to $p$.

## What to submit

- $W$: two rows of two boxes. Type a fraction as it is.
- The squares of the two distances: $d_M(g)^2$ in the top box and $d_M(h)^2$ in the bottom box.
