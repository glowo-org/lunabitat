## The prior fills what the data cannot see

The diagonal gets $\lambda = {{ k4.lam }}$, and the right-hand side gets $\lambda\,f_0$:

$$
{{ k4.Np | tex }} f = {{ k4.rp | tex }} \qquad f = {{ k4.flow | tex }}
$$

![Your edge window. The dashed green line holds the flows that the real pixels like best. The gray line drops from the prior $f_0$ to that line at a right angle, and ends at the ring. Your flow, the dot, lies on it.](figure:edge_prior_path)

Split your flow as in checkpoint 2, with $n = {{ k4.n_pair }}$ across the edge and ${{ k4.t_pair }}$ along it.

**Along the edge** only the prior has an opinion. Take the dot product of ${{ k4.t_pair }}$ with the prior, then with your flow:

$$
{{ k4.along_prior_work }} = {{ k4.along_prior }} \qquad {{ k4.along_flow_work }} = {{ k4.along_flow }}
$$

They agree exactly. The real pixels cannot see this direction, so the prior gives the whole answer, however small $\lambda$ is.

**Across the edge** both have an opinion. The real pixels want $n \cdot f = {{ k4.level }}$, and the prior has $n \cdot f_0 = {{ k4.across_prior }}$. Your flow has their weighted mean, with the weight ${{ k4.size }}$ for the data, as in checkpoint 2, and $\lambda = {{ k4.lam }}$ for the prior:

$$
n \cdot f = {{ k4.across_work }} = {{ k4.across_flow }}
$$

So here $\lambda$ says how far you trust the prior against the data. With a very small one your flow goes to the ring. With a very large one it goes to the prior: the tracker repeats its last answer and does not look at the new frame.

The slip is to add $f_0$ itself to the right-hand side. The weight of a row multiplies its $b$ too, so it must be $\lambda\,f_0$. With $A^\top b + f_0$ the flow would be {{ k4.once_flow }}.

**Horn–Schunck optical flow** does this for every pixel of an image. Its prior for a pixel is the mean flow of the pixels around it, so the motion of the corners spreads along the edges between them.

## One system for all of it

$$
(A^\top W A + \lambda I)\,f = A^\top W b + \lambda\,f_0
$$

A weight multiplies the term of its equation in both sums. Damping adds one made-up equation for each unknown, each with the weight $\lambda$. Together they say $f = f_0$. Both are plain least squares on a changed system.

Next in this block is *A Fit That Must Not Square*: least squares in code, and what goes wrong when $A^\top A$ is formed from columns that are nearly parallel.
