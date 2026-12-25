## One part of the flow for each singular value

The columns of $A$ are independent, so one flow fits best, and it solves the normal equations $A^\top A\,f = A^\top b$. Move $A^\top A$ to the other side:

$$
A^+ = (A^\top A)^{-1} A^\top = \frac{1}{ {{ k3.det }} } {{ k3.adj | tex }} A^\top = {{ k3.Ap | tex }} \qquad f = A^+ b = {{ k3.f | tex }}
$$

For the edge this formula breaks down: $A_1^\top A_1$ has the determinant 0, and a whole line of flows fits equally well. The singular value decomposition still works. $A_1 = \sigma_1\,u_1 v_1^\top$ sends $v_1$ to $\sigma_1 u_1$. So its pseudo-inverse leads back from $u_1$ to $\frac{1}{\sigma_1} v_1$, and it sends everything at a right angle to $u_1$ to 0:

$$
f_1 = \frac{u_1 \cdot b}{\sigma_1}\, v_1 = \frac{(A\,v_1) \cdot b}{\sigma_1^2}\, v_1 = \frac{ {{ k3.c }} }{ {{ k3.n }} \cdot {{ k3.l1 }} } {{ k3.w1 | tex }} = {{ k3.f1 | tex }}
$$

![Green: the flow $f$ of your window. Dashed: all the least-squares flows of the edge. Purple: the shortest of them, $f_1$, on the line of $v_1$ (blue).](figure:two_flows)

The two answers belong together. $A^+$ has two parts, $\frac{1}{\sigma_1} v_1 u_1^\top + \frac{1}{\sigma_2} v_2 u_2^\top$, and $A_1^+$ is the first of them. So $f_1$ is the part of $f$ along $v_1$: its shadow on the blue line. Along $v_2$ the edge reads nothing, and there its answer is 0. This is the normal flow of *When the Data Cannot Decide*.

The slip here is to divide by $\sigma_1$ once only. $A\,v_1$ is $\sigma_1 u_1$, a vector of the length $\sigma_1$ and not 1, so the flow $\frac{(A\,v_1) \cdot b}{\sigma_1}\, v_1$ is $\sigma_1$ times too long: about ${{ k3.once }}$ pixels, where $f_1$ has about ${{ k3.right }}$.

If this checkpoint was harder than it should be, the practice problem for it is *The Nearest Thing to an Inverse*.

## Next

The tracker has a second window, on another point of the image.
