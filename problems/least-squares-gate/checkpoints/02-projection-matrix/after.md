## What no flow explains has one direction

![Your $b$ split in two. The green arrow $p = P\,b$ lies in the plane of the columns: it is what the best flow explains. The purple arrow $e$ stands at a right angle to the plane: no flow can reach it.](figure:second_split)

The formula $P = A\,(A^\top A)^{-1} A^\top$ gives your matrix, after a long product. With three pixels and two unknowns there is a shorter way. Only one direction stands at a right angle to the plane, and the [cross product](concept:cross-product) of the columns gives it:

$$
a_1 \times a_2 = {{ k2.cross | tex }}{% if k2.scaled %} = {{ k2.r22 }}\,{{ k2.n | tex }}{% endif %} \qquad n = {{ k2.n | tex }} \qquad n \cdot n = {{ k2.nn }}
$$

To project onto the plane is to take away the part along $n$:

$$
P = I - \frac{n\,n^\top}{n \cdot n} = I - \frac{1}{ {{ k2.nn }} }{{ k2.n_outer | tex }} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}
$$

That part is what no flow explains. In frame 2, $n \cdot b = {{ k2.nb_work }} = {{ k2.nb }}$, so

$$
e = b - P\,b = \frac{n \cdot b}{n \cdot n}\,n = {{ k2.share_work }}\,n = {{ k2.e | tex }}
$$

A tracker watches the size of $e$. When it is large, something has moved in front of the point or the patch has changed, and the tracker stops following the point.

The slip here is to project onto $a_1$ and onto $a_2$ and add the two results. That is right only for columns at a right angle, and yours have $a_1 \cdot a_2 = {{ k1.N[0][1] }}$.

If this checkpoint was harder than it should be, the practice problem for it is *What a Fit Can Reach*.

## Next

The tracker solves the same kind of system for every frame, with the same $A$. So it prepares $A$ once, and then each frame takes little work.
