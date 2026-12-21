## Your flow

The diagonal gets $\lambda = {{ k4.lam }}$, and the right-hand side gets $\lambda\,f_0 = {{ k4.lam_prior | tex }}$:

$$
{{ k4.Np | tex }} f = {{ k4.rp | tex }} \qquad f = {{ k4.flow | tex }}
$$

![Your edge window. The dashed green line holds the flows that the real pixels like best. The gray line drops from the prior $f_0$ to that line at a right angle, and ends at the ring. Your flow, the dot, lies on the gray line between the two. Pixel 1 is blue, pixel 2 orange, pixel 3 teal.](figure:edge_prior_path)

## Across the edge and along it

Split your flow as in checkpoint 2. The direction across the edge is $n = {{ k4.n_pair }}$, and the direction along it is ${{ k4.t_pair }}$, at a right angle to $n$.

**Across the edge** both sides have an opinion. The real pixels want $n \cdot f = {{ k4.level }}$, the line of their least-squares flows. The prior has $n \cdot f_0 = {{ k4.across_prior }}$. Your flow has $n \cdot f = {{ k4.across_flow }}$, between the two. It is their mean, with the weights that you met in checkpoint 2: ${{ k4.size }}$ for the data and $\lambda = {{ k4.lam }}$ for the prior.

$$
{{ k4.across_work }} = {{ k4.across_flow }}
$$

**Along the edge** only the prior has an opinion. Dot the prior and your flow with ${{ k4.t_pair }}$:

$$
{{ k4.along_prior_work }} = {{ k4.along_prior }} \qquad {{ k4.along_flow_work }} = {{ k4.along_flow }}
$$

They agree exactly. The real pixels cannot see this direction, so the prior fills it, and $\lambda$ does not matter there.

That is the whole idea of a prior. It takes part in every direction, with the weight $\lambda$. Where the data are strong, it changes little. Where the data are silent, it gives the whole answer.

<!-- page -->

## The two ends of the dial

In the picture your flow lies on the gray line, ${{ k4.lost }}$ of the way from the ring to the prior. $\lambda$ sets that place.

- Let $\lambda$ go to 0, and the flow goes to the ring, ${{ k4.foot_pair }}$. That is the least-squares flow nearest to the prior. In checkpoint 2 the prior was the origin, and this flow was the normal flow.
- Let $\lambda$ grow, and the flow goes to the prior itself. A tracker with a huge $\lambda$ repeats its last answer and does not look at the new frame.

So $\lambda$ says how far the prior is trusted against the data. Noisy pixels and a steady scene call for a large one. Clean pixels and a quick scene call for a small one.

## Two slips to avoid

- **The prior left out.** $(A^\top A + \lambda I)\,f = A^\top b$ damps towards $(0, 0)$. For your window it gives {{ k4.dropped_flow }}, a flow with nothing along the edge: dotted with ${{ k4.t_pair }}$ it is 0, where your prior has ${{ k4.along_prior }}$.
- **The $\lambda$ left off the prior.** The made-up pixels have the weight $\lambda$, and it multiplies their $b$ too. With $A^\top b + f_0$ on the right the flow would be {{ k4.once_flow }}.

## Where you will meet this

- **Horn–Schunck optical flow** computes a flow for every pixel of an image. Its prior for a pixel is the mean flow of the pixels around it. On an edge that prior fills the direction along the edge, as yours did, and the motion of the corners spreads along the edges between them.
- **Levenberg–Marquardt** fits camera poses, lens parameters and 3D points. Its prior is the current estimate: each step is damped towards "stay where you are", so a bad step cannot throw the estimate far away.
- **Ridge regression** and weight decay in machine learning are the damping of checkpoint 3, with the prior at zero.

## Three lines to keep

- A weight $w_i$ multiplies the term of equation $i$ in both sums of the normal equations: $A^\top W A\,f = A^\top W b$. As a scaled row, it is the row times $\sqrt{w_i}$.
- Damping adds made-up equations, one for each unknown, with the weight $\lambda$. They say $f = f_0$:

$$
(A^\top W A + \lambda I)\,f = A^\top W b + \lambda\,f_0
$$

- Both are plain least squares on a changed system. $\lambda$ says how far the prior is trusted against the data, and in a direction that the data cannot see the prior decides alone.

## What to practise next

- *Lucas–Kanade Flow*: the plain window in code, for a whole image of points. It answers $(0, 0)$ where you damped.
- *Harris Corner Response*: the same matrix $A^\top A$ read as a test. It tells a corner from an edge before any flow is computed.
- If the line of solutions in checkpoint 2 was hard to see, go back to *None, One or a Line of Them*.
- If the normal equations themselves were slow, go back to *The Line Nobody Is On*.
- *A Fit That Must Not Square*, the next problem of this block: least squares in code, and what goes wrong when $A^\top A$ is formed from columns that are nearly parallel.
