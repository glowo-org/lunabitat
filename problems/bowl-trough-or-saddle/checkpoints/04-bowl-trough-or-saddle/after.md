## The signs of the eigenvalues

$$
H_A: \ {{ sh.A.poly }} = 0, \quad \lambda = {{ sh.A.l1 }}, \ {{ sh.A.l2 }} \qquad\qquad H_B: \ {{ sh.B.poly }} = 0, \quad \lambda = {{ sh.B.l1 }}, \ {{ sh.B.l2 }}
$$

Along its own axes every form is $\lambda_1 s^2 + \lambda_2 t^2$, as in checkpoint 2. So the two signs decide the shape:

- **both positive**: it rises in every direction, a bowl;
- **both negative**: it falls in every direction, a bowl upside down;
- **one of each**: it rises along one eigenvector and falls along the other, a saddle;
- **one is 0, the other positive**: it stays level along the eigenvector of 0, a trough.

Your $H_{{ sh.blob_name }}$ is {{ sh.blob.kind }}: {% if mode == "dark" %}the response is lowest at the keypoint, a dark blob{% else %}the response is highest at the keypoint, a bright blob{% endif %}. Your $H_{{ saddle }}$ is a saddle, so it is not a blob.

![The level curves of $d^\top H\, d$ around each keypoint: solid where the form is positive, dashed where it is negative. The arrows are the unit eigenvectors, each with its eigenvalue.](figure:two_keypoints)

## The diagonal does not show it

Both diagonal entries of $H_{{ saddle }}$ are positive: ${{ sh.saddle.H[0][0] }}$ and ${{ sh.saddle.H[1][1] }}$. They say that the surface rises along $x$ and along $y$, and no more. Between the axes it falls: the eigenvalue ${{ sh.saddle.l2 }}$ has a direction of its own. The determinant sees it without solving anything: it is the product of the eigenvalues, so a negative determinant, here ${{ sh.saddle.det }}$, always means a saddle.

## How near to a trough

For your blob, $\operatorname{tr} H = {{ sh.blob.tr }}$ and $\det H = {{ sh.blob.det }}$:

$$
\frac{(\operatorname{tr} H)^2}{\det H} = {{ sh.edge_sum }} = {{ sh.edge }}
$$

Divide the eigenvalue of the larger size by the other, and call that ratio $r$; here $r = {{ sh.r }}$. So the eigenvalues are $r\mu$ and $\mu$. The trace is their sum, $(r + 1)\,\mu$, and the determinant is their product, $r\mu^2$. In the fraction $\mu^2$ cancels, and $(r + 1)^2 / r$ is left. It is 4 for a round bowl, $r = 1$, and it grows without limit as the bowl stretches into a trough.

A keypoint on an edge is nearly a trough: the detector cannot place it along the edge, just as the tracker could not along the long axis of checkpoint 3. SIFT first drops every keypoint with a negative determinant: a saddle. Then it drops a keypoint when this number is above $(10 + 1)^2 / 10 = 12.1$, that is, when $r$ is above 10. Yours is {% if kept %}below that, and it is kept{% else %}above that, and it is dropped{% endif %}.

## What comes next

You can now read a symmetric matrix as a surface: its eigenvalues give the shape and the steepness, its eigenvectors the directions. *One Patch, Followed* is the gate of this block: it checks eigenvalues, eigenvectors and forms once more, without explanations.
