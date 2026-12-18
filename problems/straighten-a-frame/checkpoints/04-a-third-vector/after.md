## Your third column

![Left: your $a_3$ split. The purple arrow is its part in the plane of $q_1$ and $q_2$ (the gray patch), and the green arrow $u_3$ is what is left, at a right angle to the plane. Right: the frame, much larger, seen from the same side: $q_1$, $q_2$, your $q_3$, and the cross product $q_1 \times q_2$ (dashed).](figure:third_steps)

The two dot products are $q_1 \cdot a_3 = {{ k4.dots1 }} = {{ k4.r13 }}$ and $q_2 \cdot a_3 = {{ k4.dots2 }} = {{ k4.r23 }}$. So

$$
u_3 = a_3 {{ k4.less }} = {{ k4.u3 | tex }}
$$

Its length is $\sqrt{ {{ k4.sq3 }} } = \sqrt{ {{ k4.n3 }} } = {{ k4.r33 }}$, and

$$
q_3 = {{ k4.q3 | tex }}
$$

The third column of $T$ is $({{ k4.r13 }}, {{ k4.r23 }}, {{ k4.r33 }})$.

## Not the cross product

Compare your $q_3$ with the third column of your rotation:

$$
q_3 = {{ k4.q3 | tex }} \qquad q_1 \times q_2 = {{ k4.cross | tex }}
$$

They are opposite. Look at the right picture: both have length 1, and both stand at a right angle to $q_1$ and $q_2$. They are the only two arrows that do.

Gram–Schmidt takes the one on the side of $a_3$. You saw the same in the plane, where $q_2$ took the side of $a_2$. Your $a_3$ lies on the side of the plane that the cross product points away from: $(q_1 \times q_2) \cdot a_3 = {{ k4.signed }}$, a negative number.

So put your three vectors into a matrix:

$$
Q = {{ k4.Q | tex }}
$$

It passes the test $Q^\top Q = I$. But it is not a rotation. Its determinant is $-1$: it is a rotation together with a mirror. Such a matrix turns a right hand into a left hand, and no cup can be turned like that. As a pose it means nothing.

## Why the six numbers stop at two

You can tell this before you start. The three arrows are the columns of

$$
A = {{ k4.A | tex }} = QT \qquad T = {{ k4.T | tex }}
$$

The determinant of a product is the product of the determinants (*Undoing a Warp*). $T$ is triangular, so its determinant is the product of its diagonal: ${{ k4.det_work }} = {{ k4.det_T }}$. The diagonal holds lengths, so this product is positive, whatever the three arrows are. So $\det Q$ always has the sign of $\det A$. Yours is $\det A = {{ k4.det }}$, and $\det Q = -1$.

Nine free numbers give a negative determinant as easily as a positive one. Had the network given the opposite arrow ${{ k4.flipped }}$ in place of your $a_3$, Gram–Schmidt would have ended with $q_1 \times q_2$, and $Q$ would be a rotation.

With six numbers this cannot happen. There is no third arrow to pick a side, and the cross product always takes the side that makes a rotation. That is why the 6D representation stops after two arrows.

## The whole factorisation

The method works for any number of vectors, as long as none of them is a combination of the ones before it. Each new vector loses its parts along the $q$'s that are already there. The dot products on the way fill the next column of $T$ above the diagonal, and the length of what is left goes on the diagonal.

## What to practise next

You made a frame out of vectors that were not one, kept the numbers of the way in a triangular factor, and saw when the frame is a rotation and when it is a mirror image.

- If move 2 was slow, go back to *Along the Line and Away from It*: it trains the split of a vector along a direction.
- If the test $Q^\top Q = I$ or the two candidates for a third column were new to you, *The Transpose Leads Back* trains both.
- If the cross product cost you time, *Normals, Areas and Lines Through Points* trains it.

Next comes the gate of this block. The factor $T$ comes back in *What a Fit Can Reach*, where $A = QT$ solves a fit without the product $A^\top A$.
