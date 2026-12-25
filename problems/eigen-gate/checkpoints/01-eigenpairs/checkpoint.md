---
title: "Eigenvectors: what the warp only stretches"
kind: answer
skills: [eigenvalues-and-eigenvectors]
fields: [lams, v1, v2]
up_to_lams: order
up_to_v1: scale
up_to_v2: scale
label_lams: "The two eigenvalues of $W = {{ W | tex }}$, in either order"
label_v1: "An eigenvector $v_1$ of $W$ for its **larger** eigenvalue $\lambda_1$: its $x$ entry in the top box. Any arrow on its line passes, except the zero vector"
label_v2: "An eigenvector $v_2$ of $W$ for its **smaller** eigenvalue $\lambda_2$: its $x$ entry in the top box"
---
Between two frames, the picture inside your patch is warped by

$$
W = {{ W | tex }}
$$

![The square on the unit arrows of the two axes (dashed), and what $W$ makes of it. The blue arrow is the first column of $W$, the orange arrow the second.](figure:your_warp)

An **eigenvector** of $W$ is an arrow $v$, not the zero vector, that $W$ only stretches: $Wv = \lambda\,v$. The number $\lambda$ is its **eigenvalue**.

## What to submit

- The two eigenvalues of $W$, in either order.
- An eigenvector $v_1$ for the larger eigenvalue and an eigenvector $v_2$ for the smaller one: the $x$ entry in the top box. Any arrow on the right line passes, except the zero vector.
