## Two arrows are enough for a rotation

![Left: your $a_2$ split by move 2, in space: its part along $q_1$ (purple) and what is left, $u_2$ (green). Right: the three columns of your rotation, much larger, seen from the same side.](figure:frame_made)

Your $a_1$ has length ${{ k2.t11 }}$, and $q_1 \cdot a_2 = {{ k2.dots }} = {{ k2.t12 }}$. So

$$
q_1 = {{ k2.q1 | tex }} \qquad u_2 = a_2 {{ k2.less }} = {{ k2.u2 | tex }}
$$

$u_2$ has length ${{ k2.t22 }}$. Divide by it to get $q_2$, and the cross product gives the third column:

$$
R = \begin{bmatrix} q_1 & q_2 & q_1 \times q_2 \end{bmatrix} = {{ k2.R | tex }}
$$

Compare the two pictures. $a_1$ kept its direction and lost its length. $a_2$ was bent, but it never left the plane of the two arrows, because $u_2$ is $a_2$ minus a multiple of $q_1$. The third column is the normal of that plane.

So a network may put out any two arrows that do not lie on one line, and the rotation is always exact. And when the six numbers change a little, the rotation changes a little, which makes them easy to learn. This way of writing a rotation is called the **6D representation**.

The same moves repair a matrix that is only close to a rotation: run them on its first two columns.

## Next

The recipe met three numbers on the way and dropped them:

$$
\lVert a_1 \rVert = {{ k2.t11 }} \qquad q_1 \cdot a_2 = {{ k2.t12 }} \qquad \lVert u_2 \rVert = {{ k2.t22 }}
$$

They are worth keeping. The next checkpoint shows why.
