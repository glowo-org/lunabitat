## The roots of the eigenvalues of $A^\top A$

The squared length of the readings is a quadratic form of the flow: $\lVert A\,d \rVert^2 = d^\top (A^\top A)\, d$. On unit flows it runs from the smallest eigenvalue of $A^\top A$ to the largest.

$$
A^\top A = {{ k1.G | tex }} \qquad {{ k1.poly }} = {{ k1.factored }}
$$

So $\sigma_1 = \sqrt{ {{ k1.l1 }} }{% if k1.s1 != "\\sqrt{" ~ k1.l1 ~ "}" %} = {{ k1.s1 }}{% endif %}$ and $\sigma_2 = \sqrt{ {{ k1.l2 }} }{% if k1.s2 != "\\sqrt{" ~ k1.l2 ~ "}" %} = {{ k1.s2 }}{% endif %}$. The form is largest along the eigenvector of ${{ k1.l1 }}$, which is $({{ k1.w1 | join(', ') }})$. Make it a unit vector:

$$
v_1 = {{ k1.v1 }} \qquad A\,v_1 = {{ k1.a1 }}
$$

![Start at the centre and go in the direction of a unit flow $d$ until you meet the curve. The distance you have gone is $\lVert A\,d \rVert$, the length of the readings for that flow. Blue: the longest distance, $\sigma_1$. Orange: the shortest, $\sigma_2$. The two black dots belong to the flows $(1, 0)$ and $(0, 1)$.](figure:every_direction)

The blue direction is that of $v_1$. The orange one stands at a right angle to it, since both are eigenvectors of the symmetric matrix $A^\top A$.

For the tracker, $\sigma_2$ is the number to watch. A window is good to follow when it reads even its weakest flow strongly.

The slip here is to read the singular values off the columns of $A$. The columns have the lengths ${{ k1.col1 }}{{ k1.col1_dec }}$ and ${{ k1.col2 }}{{ k1.col2_dec }}$, the roots of the diagonal of $A^\top A$. But a column is only what the window reads for the flow $(1, 0)$ or $(0, 1)$, the two black dots in the picture. These are two directions among all the others, so both lengths lie between $\sigma_2 = {{ k1.s2 }}{{ k1.s2_dec }}$ and $\sigma_1 = {{ k1.s1 }}{{ k1.s1_dec }}$.

If this checkpoint was harder than it should be, the practice problem for it is *Turn, Stretch, Turn*.

## Next

The same window, and the edge that is nearest to it.
