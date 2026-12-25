## Two products, one quotient

$$
z_1 = M z_0 = {{ sh.z1 | tex }} \qquad z_2 = M z_1 = {{ sh.z2 | tex }}{% if sh.factor > 1 %} = {{ sh.factor }} {{ sh.short_x | tex }}{% endif %}
$$

{% if sh.factor > 1 %}Only the direction counts, so go on with the short vector $({{ sh.short_x | join(', ') }})$. $M$ sends it{% else %}$M$ sends $z_2${% endif %} to $({{ sh.image | join(', ') }})$, and

$$
r(z_2) = \frac{z_2 \cdot M z_2}{z_2 \cdot z_2} = \frac{ {{ sh.top_sum }} }{ {{ sh.bottom_sum }} } = {% if sh.rq_whole %}{{ sh.rq }}{% else %}\frac{ {{ sh.top }} }{ {{ sh.bottom }} } \approx {{ sh.rq_decimal }}{% endif %}
$$

Checkpoint 3 gave the largest eigenvalue of $M$ exactly: $\lambda_1 = {{ sh.t1 }}$. After two products the quotient is ${{ sh.gap }}$ below it, and every further product brings it closer.

Why? Your $z_0$ is a mix of the eigenvectors $q_1$ and $q_2$ of $M$. Every product with $M$ multiplies the piece along $q_1$ by $\lambda_1 = {{ sh.t1 }}$ and the piece along $q_2$ by $\lambda_2 = {{ sh.t2 }}$. So the second piece falls behind, by the factor $\lambda_2 / \lambda_1 \approx {{ sh.ratio }}$ with every product, and the vector turns towards the line of $q_1$:

![Your $z_0$, $z_1$ and $z_2$, each drawn with the length 1. They turn towards the line of $q_1$ (dashed).](figure:closing_in)

For an eigenvector the quotient is exactly its eigenvalue, and for a vector close to one it is close. This is **power iteration**. It needs nothing but products with $M$, so it also works for a matrix that is far too large to solve by hand.

The slip here is to stop at $z_2 \cdot M z_2$ and not divide. For the $z_2$ above, that number is ${{ sh.undivided }}${% if sh.factor > 1 %}, and for the short vector it is ${{ sh.undivided_short }}${% endif %}: it grows with the length of the vector. Dividing by $z_2 \cdot z_2$ takes the length out, and what is left depends on the direction alone.

If this checkpoint was harder than it should be, the practice problem for it is *Again and Again*, whose last checkpoint does these steps.

## The block is done

With this gate accepted, the block *Eigenvalues and eigenvectors* is behind you.

The next block is *The singular value decomposition*, and it starts with *Turn, Stretch, Turn*. Your warp $W$ is not symmetric, so the two directions that it keeps do not stand at a right angle. The next block shows that every matrix, symmetric or not, has two directions at a right angle that stay at a right angle. You find them with a symmetric matrix, so everything you did with $M$ comes back.
