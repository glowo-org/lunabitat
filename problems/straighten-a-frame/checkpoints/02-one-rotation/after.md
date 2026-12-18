## Your rotation

![Left: your $a_2$ split by move 2, in space. The purple bar on the line of $a_1$ is its part along $q_1$, and the green arrow $u_2$ is what is left. Right: the three columns of your rotation, much larger, seen from the same side.](figure:frame_made)

**Move 1.** $\lVert a_1 \rVert = \sqrt{ {{ k2.sq1 }} } = \sqrt{ {{ k2.n1 }} } = {{ k2.t11 }}$, so

$$
q_1 = {{ k2.q1 | tex }}
$$

**Move 2.** $q_1 \cdot a_2 = {{ k2.dots }} = {{ k2.t12 }}$, so

$$
u_2 = a_2 {{ k2.less }} = {{ k2.u2 | tex }}
$$

**Move 3.** $\lVert u_2 \rVert = \sqrt{ {{ k2.sq2 }} } = \sqrt{ {{ k2.n2 }} } = {{ k2.t22 }}$, so

$$
q_2 = {{ k2.q2 | tex }}
$$

**The cross product.** Its top entry is ${{ k2.cross_first }} = {{ k2.q3[0] }}$, and the whole vector is

$$
q_1 \times q_2 = {{ k2.q3 | tex }}
$$

So the six numbers gave the rotation

$$
R = {{ k2.R | tex }}
$$

## What became of the six numbers

Compare the two pictures. $a_1$ kept its direction and lost its length. $a_2$ was bent, but it never left the plane of the two arrows: $u_2$ is $a_2$ minus a multiple of $q_1$. So $q_1$ and $q_2$ lie in the plane of $a_1$ and $a_2$, and the third column is the normal of that plane.

The lengths did not matter. Put $2\,a_1$ in place of $a_1$: move 1 gives the same $q_1$, and the rotation is the same. A rotation of space is fixed by three numbers, and the network gave six. The recipe dropped the other three on the way.

This is what makes the six numbers easy to learn. Every pair of arrows gives a rotation, as long as the two do not lie on one line. And when the six numbers change a little, the rotation changes a little. Three angles, or the four numbers of a quaternion, cannot promise that: somewhere they must jump while the rotation moves smoothly, and a network learns jumps badly. This way of writing a rotation is called the **6D representation** (Zhou and others, *On the Continuity of Rotation Representations in Neural Networks*, 2019).

## The same repair for a marker

*Homography from Point Matches* found the homography $H$ of a flat marker. Take away the camera matrix: the first two columns of $K^{-1}H$ are the first two columns of the marker's rotation, times one common factor. That is the theory. The pixels are noisy, so in practice these two columns have different lengths and are not at a right angle.

The simplest repair is the one you just did: Gram–Schmidt on the two columns, and a cross product for the third.

## Next

The recipe met three numbers on the way and dropped them:

$$
\lVert a_1 \rVert = {{ k2.t11 }} \qquad q_1 \cdot a_2 = {{ k2.t12 }} \qquad \lVert u_2 \rVert = {{ k2.t22 }}
$$

They are worth keeping. The next checkpoint shows why.
