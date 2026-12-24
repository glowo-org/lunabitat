## What $R$ drops, $T$ keeps

![Left: your $a_2$ split. The purple bar is its part along $q_1$, and the green arrow $u_2$ is what is left. Right: the three columns of $R$, much larger, seen from the same side.](figure:frame_made)

Your $a_1$ has length ${{ k3.t11 }}$. Divide by it to get $q_1$. Then $q_1 \cdot a_2 = {{ k3.dots }} = {{ k3.t12 }}$ says how much of $q_1$ is in $a_2$, and $u_2$ is what is left without it:

$$
q_1 = {{ k3.q1 | tex }} \qquad u_2 = a_2 {{ k3.less }} = {{ k3.u2 | tex }}
$$

$u_2$ has length ${{ k3.t22 }}$. Divide by it to get $q_2$, and the cross product gives the third column:

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix} = {{ k3.R | tex }}
$$

$R$ is an exact rotation, however noisy the two vectors were. What the process took away is in $T$, the three numbers that you met on the way:

$$
T = \begin{bmatrix} \lVert a_1 \rVert & q_1 \cdot a_2 \\ 0 & \lVert u_2 \rVert \end{bmatrix} = {{ k3.T | tex }}
$$

So $T$ shows how far your two vectors were from a square. For a perfect square, the two lengths on the diagonal would be equal, and the number above the diagonal would be 0.

The slip here is to write $a_1 \cdot a_2 = {{ k3.a12 }}$ above the diagonal. That number still has the length of $a_1$ in it. The part of $a_2$ along the first edge is measured with $q_1$, which has length 1.

If this checkpoint was harder than it should be, the practice problem for it is *Six Numbers, One Rotation*.

## Next

The rotation says how the marker is turned. With one more vector, it also says where the camera stands.
