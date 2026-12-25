## Each change goes into both sides

Both fits are plain least squares with something added to the normal equations of this frame:

$$
A^\top A = {{ k4.N0 | tex }} \qquad A^\top b = {{ k4.r0 | tex }}
$$

**The weight.** Pixel {{ k4.heavy_no }} counts {{ k4.times }}, so its term is added {{ k4.more_words }}. Its gradient is $g = ({{ k4.heavy_g | join(',\\ ') }})$ and its $b$ is ${{ k4.heavy_b }}$:

$$
{{ k4.more_g }} = {{ k4.extra | tex }} \qquad {{ k4.more_b }} = {{ k4.extra_r | tex }}
$$

$$
{{ k4.Nw | tex }} f = {{ k4.rw | tex }} \qquad f = {{ k4.flow_w | tex }}
$$

**The damping.** The term $\lambda\,\lVert f - f_0 \rVert^2$ acts like two more pixels, with the equations $u = {{ prior[0] }}$ and $v = {{ prior[1] }}$ and the weight ${{ k4.lam }}$ each. They add $\lambda I$ to the matrix and $\lambda\,f_0$ to the right-hand side:

$$
{{ k4.Nd | tex }} f = {{ k4.rd | tex }} \qquad f = {{ k4.flow_d | tex }}
$$

![The ring is the flow with every weight 1, and the dots are your two answers. Left: as the weight grows without end, the flow follows the green path to the thick line of pixel {{ k4.heavy_no }}. Right: as $\lambda$ grows without end, it goes to $f_0$, and the tracker only repeats its last answer.](figure:two_changes)

The slip here is to change the matrix and forget the right-hand side. Then you solve another problem: the weighted one with the $b$ of pixel {{ k4.heavy_no }} divided by ${{ k4.w }}$, or the damped one with $f_0 = (0, 0)$.

If this checkpoint was harder than it should be, the practice problem for it is *When the Data Cannot Decide*.

## The block is done

With this gate accepted, the block *Least squares* is behind you.

The next block is *Eigenvalues and eigenvectors*, and it starts with *Directions That Stay*. Eigenvalues say, from the matrix $A^\top A$ alone, whether a window can be tracked at all. *Harris Corner Response* is built on that idea.
