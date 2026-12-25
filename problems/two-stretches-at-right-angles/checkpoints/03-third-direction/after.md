## Perpendicular to both

$T$ is symmetric, and $q_3$ belongs to another eigenvalue than $q_1$ and $q_2$. So it is perpendicular to both of them, and in space only one line is perpendicular to both. The [cross product](concept:cross-product) finds it. The thirds can stay out, because any length will do:

$$
{{ u1 | tex }} \times {{ u2 | tex }} = {{ cross | tex }} = {{ cross_k }} {{ u3 | tex }}
$$

You needed no determinant with a $\lambda$ in it, and no elimination. Each eigenvalue then takes one product. Here is the third:

$$
T {{ u3 | tex }} = {{ Tu3 | tex }} = {{ tl3 }} {{ u3 | tex }}, \qquad \lambda_3 = {{ tl3 }}
$$

In the same way $T q_1 = {{ tl1 }}\, q_1$ and $T q_2 = {{ tl2 }}\, q_2$. You can check all three at once. With three rows too, the eigenvalues add up to the trace, the sum of the diagonal: ${{ trace_T }} = {{ tl1 }} + {{ tl2 }} + {{ tl3 }}$.

## Why this is the flow

A pixel that moves with the flow keeps its brightness, and then $I_x\,u + I_y\,v + I_t = 0$. This is the equation of *Lucas–Kanade Flow*, and it is a dot product: $(I_x, I_y, I_t) \cdot (u, v, 1) = 0$. If every pixel of the window obeyed it exactly, $G$ would send $(u, v, 1)$ to 0, and so would $T = G^\top G$: the flow would be an eigenvector with the eigenvalue 0.

In a real video the pixels do not agree exactly. The eigenvalue says by how much: for a unit eigenvector $q$, the squares of all the dot products $(I_x, I_y, I_t) \cdot q$ add up to $\lVert Gq \rVert^2 = q \cdot (Tq) = \lambda$. So of your three directions the pixels agree best with $q_3$: ${{ tl3 }}$, against ${{ tl1 }}$ and ${{ tl2 }}$. Scaled to a last entry of 1, it is

$$
{{ third_scale }} {{ u3 | tex }} = {{ uv1_tex }}, \qquad \text{so} \quad (u, v) = \left({{ flow_tex | join(',\\ ') }}\right)
$$

![Your $q_1$, $q_2$ and the line of $q_3$ (green). It crosses the next frame at the green dot, the point $(u, v, 1)$. The thick arrow lies in that frame, from its middle to the dot: it is the flow.](figure:third_direction)

*Lucas–Kanade Flow* reads the same $T$ in another way: it uses least squares, and lets only $I_t$ be wrong. When all pixels agree, both give the same flow. Here they do not agree, so its flow would be another one.

## The slip

The flow is not the first two entries of $q_3$ as it comes out. A direction of space-time has no length of its own. The flow is a movement per frame, so the last entry must be 1: divide by it.

## Next

Back to single images. A detector reads two eigenvalues, and decides whether a window is worth following.
