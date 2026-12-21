## What the result shows

**The weight.** A pixel that counts {{ k4.times }} puts its term into both sums of the normal equations {{ k4.times }}: $A^\top W A\,f = A^\top W b$, with the weights on the diagonal of $W$. Start from the plain sums,

$$
A^\top A = {{ k4.N0 | tex }} \qquad A^\top b = {{ k4.r0 | tex }}
$$

and add the term of pixel {{ k4.heavy_no }} {{ k4.more_words }}. Its gradient is $g = ({{ k4.heavy_g | join(',\\ ') }})$ and its $b$ is ${{ k4.heavy_b }}$. So the matrix gets ${{ k4.more_g }}$ and the right-hand side gets ${{ k4.more_b }}$:

$$
{{ k4.more_g }} = {{ k4.extra | tex }} \qquad {{ k4.more_b }} = {{ k4.extra_r | tex }}
$$

$$
{{ k4.Nw | tex }} f = {{ k4.rw | tex }} \qquad f = {{ k4.flow_w | tex }}
$$

![The ring is the flow with every weight 1, {{ k4.plain }}. The dot is your weighted flow. The green path shows the flow as the weight of pixel {{ k4.heavy_no }} grows from 1 without end: it ends on the thick line, at the gray ring.](figure:later_weight)

The weight pulls the flow towards the line of pixel {{ k4.heavy_no }}. The leftover of that pixel was {{ k4.left_plain }} with every weight 1, and it is ${{ k4.left_weighted }}$ now. The leftovers of the other two pixels grow instead. A leftover is squared, so a row scaled by $s$ counts $s^2$ times. To give pixel {{ k4.heavy_no }} the weight ${{ k4.w }}$, scale its row by ${{ k4.root }}$ and not by ${{ k4.w }}$.

**The damping.** The price $\lambda\,\lVert f - f_0 \rVert^2$ is the squared leftover of two made-up equations, $u = u_0$ and $v = v_0$, each with the weight $\lambda$. Their gradients are $(1, 0)$ and $(0, 1)$. So $\lambda$ goes onto the diagonal of the matrix, and $\lambda\,f_0$ onto the right-hand side:

$$
(A^\top A + \lambda I)\,f = A^\top b + \lambda\,f_0 \qquad \lambda\,f_0 = {{ k4.lam_prior | tex }}
$$

$$
{{ k4.Nd | tex }} f = {{ k4.rd | tex }} \qquad f = {{ k4.flow_d | tex }}
$$

![The ring is again the flow with every weight 1, and the dot is your damped flow. The green path shows the flow as $\lambda$ grows from 0 without end: it starts at the ring and ends at $f_0$.](figure:later_damped)

Look at the path. With $\lambda = 0$ the tracker believes only the pixels. With a very large $\lambda$ it repeats its last answer and does not look at the frame. Your $\lambda$ sets a place in between. {% if k4.bends %}The path is not a straight line. The{% else %}Here the path is almost straight. In general it bends: the{% endif %} pixels fix the flow well in one direction and less well in another, and the flow moves towards $f_0$ first in the direction where the pixels are weak.

Both changes are plain least squares on a changed system: an equation scaled, or two equations added.

If this checkpoint was harder than it should be, the practice problem for it is *When the Data Cannot Decide*.

<!-- page -->

## One window, four views

The whole block asks one question about a system $A\,f \approx b$ with more equations than unknowns: what is the best answer? And what does it leave over? The four checkpoints answered it for one window.

**Least squares** found the flow of frame 1 from the normal equations $A^\top A\,f = A^\top b$. They say that the leftover is orthogonal to every column of $A$.

**The projection matrix** read the same fit from the side of $b$. $P$ splits every $b$ into a part that a flow explains and a part that no flow explains, and it is made of the gradients alone.

**The factors $Q$ and $R$** did the work that does not depend on the frame once. After that a frame takes two dot products and a triangular system, and $\lVert b \rVert^2 - \lVert c \rVert^2$ tells how well it fits.

**Weights and damping** changed the question. A weight says which equations to trust. Damping says what to believe where the equations are weak. Both are still least squares.

In OpenCV, `cv2.calcOpticalFlowPyrLK` runs such a window for every tracked point, on windows of a few hundred pixels, not three. *Lucas–Kanade Flow* is the same loop in code, and *Harris Corner Response* reads the matrix $A^\top A$ of a window to say whether it can be tracked at all.

## The block is done

With this gate accepted, the block *Least squares* is done.

The next block is *Eigenvalues and eigenvectors*.
