---
title: "Weights and damping: two changes to the fit"
kind: answer
skills: [regularized-least-squares]
fields: [flow_w, flow_d]
label_flow_w: "The flow of $A\,f \approx b$ for $A = {{ win.A | tex }}$ and $b = {{ k4.b | tex }}$ that makes $\sum_i w_i\,e_i^2$ as small as it can be, with the weight ${{ k4.w }}$ on pixel {{ k4.heavy_no }} and the weight 1 on the other two: $u$ in the top box, $v$ in the bottom box"
label_flow_d: "The flow that makes $\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2$ as small as it can be, with every weight 1, $\lambda = {{ k4.lam }}$ and $f_0 = {{ k4.prior_pair }}$: $u$ in the top box, $v$ in the bottom box"
---
Many frames later, the three pixels of your window read $I_t = ({{ k4.it_list }})$. The gradients are the same as before:

$$
A = {{ win.A | tex }} \qquad b = {{ k4.b | tex }}
$$

For the frame before this one, the tracker found the flow $f_0 = {{ k4.prior_pair }}$.

![The lines of the three pixels in this frame, each with the number of its pixel. The thick line belongs to pixel {{ k4.heavy_no }}. The point $f_0$ is the flow of the frame before.](figure:later_frame)

The tracker now changes the fit in two ways. Take them one at a time: each of the two flows below starts again from $A$ and $b$.

**A weight.** The tracker trusts pixel {{ k4.heavy_no }} more than the other two, because its brightness has been the least noisy so far. Its equation counts {{ k4.times }}: it has the weight $w = {{ k4.w }}$, and the other two pixels have the weight 1. The tracker looks for the flow that makes the weighted sum of squared leftovers as small as it can be:

$$
\sum_i w_i\,e_i^2
$$

**Damping.** Every pixel counts once again. The tracker does not expect the motion to change much from one frame to the next, so it keeps the flow near $f_0$. It looks for the flow that makes this sum as small as it can be, with $\lambda = {{ k4.lam }}$:

$$
\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2
$$

In both sums, $e = b - A\,f$ are the leftovers of the three pixels.

## What to submit

- The **weighted** least-squares flow: $u$ in the top box, $v$ in the bottom box.
- The **damped** flow, with every weight 1: $u$ in the top box, $v$ in the bottom box.

Both must be exact. Type a fraction as it is, for example `-7/11`. The checkpoint passes when both are right.
