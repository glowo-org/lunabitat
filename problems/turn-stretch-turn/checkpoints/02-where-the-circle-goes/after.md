## A right angle before, a right angle after

$$
v_1 = {{ w_v1_tex }}, \quad v_2 = {{ w_v2_tex }} \qquad\qquad A v_1 = {{ w_a1_tex }}, \quad A v_2 = {{ w_a2_tex }}
$$

The squared stretch is the form $x^\top G\,x$. On unit vectors it is largest along the eigenvector of the larger eigenvalue of $G$, and smallest along the other one. So $v_1$ and $v_2$ are the unit eigenvectors of $G = A^\top A$, for ${{ w_l1 }}$ and for ${{ w_l2 }}$. $G$ is symmetric, so they stand at a right angle.

Now take the dot product of your two half-axes: $\frac{1}{ {{ w_n }} } \left( {{ w_dot }} \right) = 0$. They stand at a right angle too.

![Left: $v_1$ (green) and $v_2$ (purple) on the unit circle. Right: where your $A$ sends them, the two half-axes of the ellipse. The two parts are not drawn to the same scale.](figure:axes_found)

That is no accident. Move one $A$ to the other side of the dot product:

$$
(A v_1) \cdot (A v_2) = v_1 \cdot (A^\top A\, v_2) = {{ w_l2 }}\,(v_1 \cdot v_2) = 0
$$

The right angle stays. The lengths change: from 1 to $\sigma_1$, and from 1 to $\sigma_2$. Divide each half-axis by its length, and you have two unit vectors, $u_1$ and $u_2$:

$$
A v_1 = \sigma_1 u_1, \qquad A v_2 = \sigma_2 u_2, \qquad u_1 = {{ w_u1_tex }}, \quad u_2 = {{ w_u2_tex }}
$$

## Which ellipse this is

In *Bowl, Trough or Saddle* the long axis went with the **small** eigenvalue. There you walked until the form reached a fixed value, and along the eigenvector of the large eigenvalue you were there after a short way. Here every step has the length 1, and you look at where it lands. The step along $v_1$, the eigenvector of the **large** eigenvalue of $G$, lands farthest: at the distance $\sigma_1 = \sqrt{ {{ w_l1 }} }$, and along $u_1$, not along $v_1$.

## The columns are not the half-axes

The columns of $A$ end on the ellipse too, because they are $Ae_1$ and $Ae_2$. But $e_1$ and $e_2$ are just two unit steps among all the others.

![Your $A$: the blue tip is $Ae_1$, the orange tip $Ae_2$, and the purple curve is what the unit circle becomes. Put the blue tip on $(4, 2)$ and the orange tip on $(-1, 2)$: the two columns stand at a right angle, and only then are they the two half-axes.](figure:drag_the_warp)

## Next

Two directions that go in, two factors, two directions that come out: the next step builds a warp from these six things.
