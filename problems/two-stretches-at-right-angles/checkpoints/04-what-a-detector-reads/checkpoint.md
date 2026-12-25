---
title: What a detector reads
kind: answer
fields: [mins, R]
label_mins: "The smaller eigenvalue of $M_A = {{ MA | tex }}$ at the top, and the smaller eigenvalue of $M_B = {{ MB | tex }}$ below it"
label_R: "The Harris response $R = \lambda_1 \lambda_2 - \frac{1}{20} (\lambda_1 + \lambda_2)^2$ of window $A$"
---
A detector looks through an image for windows that a tracker can follow. Here are two windows it has to judge.

![Windows $A$ and $B$, each with the gradients of its three pixels.](figure:two_windows)

Their structure tensors are

$$
M_A = {{ MA | tex }} \qquad\qquad M_B = {{ MB | tex }}
$$

Two well-known detectors give a window a score. Both read it from the eigenvalues $\lambda_1 \ge \lambda_2$ of its structure tensor.

- **Shi–Tomasi** (`cv2.goodFeaturesToTrack`): the score is the smaller eigenvalue, $\lambda_2$.
- **Harris**: the score is the **response** $R = \lambda_1 \lambda_2 - k\,(\lambda_1 + \lambda_2)^2$, with a small constant $k$. Here $k = \frac{1}{20}$.

## What to submit

- The smaller eigenvalue of $M_A$, and below it the smaller eigenvalue of $M_B$.
- The Harris response $R$ of window $A$, for $k = \frac{1}{20}$: one number, as a fraction or as a decimal (`61/20` or `3.05`).
