---
title: "Weights and damping: two changes to the fit"
kind: answer
skills: [regularized-least-squares]
fields: [flow_w, flow_d]
label_flow_w: "The flow of $A\,f \approx b$ for $A = {{ win.A | tex }}$ and $b = {{ k4.b | tex }}$ that makes $\sum_i w_i\,e_i^2$ as small as it can be, with the weight ${{ k4.w }}$ on pixel {{ k4.heavy_no }} and the weight 1 on the other two: $u$ in the top box, $v$ in the bottom box"
label_flow_d: "The flow that makes $\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2$ as small as it can be, with every weight 1, $\lambda = {{ k4.lam }}$ and $f_0 = {{ k4.prior_pair }}$: $u$ in the top box, $v$ in the bottom box"
---
Many frames later, the three pixels of your window read $I_t = ({{ k4.it_list }})$:

$$
A = {{ win.A | tex }} \qquad b = {{ k4.b | tex }}
$$

For the frame before this one, the tracker found the flow $f_0 = {{ k4.prior_pair }}$.

![The lines of the three pixels in this frame, each with the number of its pixel. The thick line belongs to pixel {{ k4.heavy_no }}. The point $f_0$ is the flow of the frame before.](figure:later_frame)

The tracker now changes the fit in two ways. Take them one at a time: each starts again from $A$ and $b$. In both, $e = b - A\,f$ are the leftovers of the three pixels.

**A weight.** The brightness of pixel {{ k4.heavy_no }} has been the least noisy so far, so the tracker trusts it more. This pixel has the weight $w = {{ k4.w }}$, and the other two have the weight 1. The **weighted** flow makes this sum as small as it can be:

$$
\sum_i w_i\,e_i^2
$$

**Damping.** Every weight is 1 again. The motion should not change much from one frame to the next, so the tracker keeps the flow near $f_0$. With $\lambda = {{ k4.lam }}$, the **damped** flow makes this sum as small as it can be:

$$
\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2
$$

## What to submit

- The **weighted** flow: $u$ in the top box, $v$ in the bottom box.
- The **damped** flow: $u$ in the top box, $v$ in the bottom box.
