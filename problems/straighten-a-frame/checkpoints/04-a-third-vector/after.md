## The third arrow picks the side

![Left: your $a_3$ split into its part in the plane of $q_1$ and $q_2$ (purple) and what is left, $u_3$ (green). Right: the frame, much larger, seen from the same side, with your $q_3$ and the cross product $q_1 \times q_2$ (dashed).](figure:third_steps)

The third column of $T$ is $({{ k4.r13 }}, {{ k4.r23 }}, {{ k4.r33 }})$, where ${{ k4.r33 }}$ is the length of

$$
u_3 = a_3 {{ k4.less }} = {{ k4.u3 | tex }}
$$

Now compare your $q_3$ with the third column of your rotation:

$$
q_3 = {{ k4.q3 | tex }} \qquad q_1 \times q_2 = {{ k4.cross | tex }}
$$

They are opposite. Only these two arrows have length 1 and stand at a right angle to $q_1$ and $q_2$, and Gram–Schmidt takes the one on the side of $a_3$: $a_3$ only loses its part in the plane, so what is left stays on its side. Your $a_3$ lies on the side that the cross product points away from: $(q_1 \times q_2) \cdot a_3 = {{ k4.signed }}$ is negative.

So your three vectors make the matrix

$$
Q = {{ k4.Q | tex }}
$$

It passes the test $Q^\top Q = I$, but it is not a rotation. Its determinant is $-1$: it is a rotation together with a mirror. It turns a right hand into a left hand, and no cup can be turned like that.

## Why the network gives two arrows, not three

Nine free numbers can put $a_3$ on either side of the plane. With six numbers there is no third arrow to pick a side, and the cross product always takes the side that makes a rotation.

The moves themselves go on for any number of vectors, as long as none of them is a combination of the ones before it. Each new one loses its parts along the $q$'s that are already there. $Q$ keeps the frame, and $T$ remembers what was taken away.
