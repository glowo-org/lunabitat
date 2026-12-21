## What the result shows

The projection onto the plane of the columns is $P = A\,(A^\top A)^{-1} A^\top$. Your $A^\top A$ has the determinant ${{ k2.det }}$, so that is a long product.

For three pixels and two unknowns there is a shorter way. The plane of the columns has one direction at a right angle to it, its normal. The cross product of the columns gives it:

$$
a_1 \times a_2 = {{ k2.cross | tex }}{% if k2.scaled %} = {{ k2.r22 }}\,{{ k2.n | tex }}{% endif %} \qquad n = {{ k2.n | tex }} \qquad n \cdot n = {{ k2.nn }}
$$

Projecting onto the plane is the same as taking away the part along $n$:

$$
P = I - \frac{n\,n^\top}{n \cdot n} = I - \frac{1}{ {{ k2.nn }} }{{ k2.n_outer | tex }} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}
$$

Both ways give the same matrix. Notice what $P$ is made of: the gradients, and nothing else. The tracker can build it once and use it for every frame.

For frame 2, $n \cdot b = {{ k2.nb_work }} = {{ k2.nb }}$, so the part of $b$ along $n$ is

$$
e = b - P\,b = \frac{n \cdot b}{n \cdot n}\,n = {{ k2.share_work }}\,n = {% if k2.reduces %}{{ k2.share }} = {% endif %}{{ k2.e | tex }}
$$

![Your $b$ split in two. The green arrow $p = P\,b$ lies in the plane of the columns: it is what the best flow explains. The purple arrow $e$ stands at a right angle to the plane: no flow can reach it.](figure:second_split)

The fitted part is $p = P\,b = {{ k2.fit_pair }}$. It is a mix of $a_1$ and $a_2$, and the amounts of the mix are the least-squares flow of frame 2. You did not need that flow to find $e$.

Compare with checkpoint 1. The leftover of frame 1 was ${{ k2.first_share }}$, and the leftover of frame 2 is ${{ k2.share }}$: both lie along $n$. With three pixels and two unknowns, one direction is all that a fit can leave over.

A tracker watches the size of $e$. A small leftover is noise. A large one means that no motion of the window explains the frame: something has moved in front of the point, or the patch has changed. Then the tracker stops following the point. Yours is large only so that the numbers stay exact.

If this checkpoint was harder than it should be, the practice problem for it is *What a Fit Can Reach*.

## Next

The tracker solves the same kind of system for every frame, with the same $A$. So it prepares $A$ once, and then each frame takes little work.
