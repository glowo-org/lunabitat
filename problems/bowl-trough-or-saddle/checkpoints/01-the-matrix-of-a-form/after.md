## Half of the mixed term in each corner

Multiply the product out, and the form has three terms:

$$
d^\top M\, d = a\,u^2 + 2b\,uv + c\,v^2
$$

The shift $(1, 0)$ leaves only the first term, so $a = {{ E10 }}$. The shift $(0, 1)$ leaves only the last, so $c = {{ E01 }}$. At $(1, 1)$ all three count: $a + 2b + c = {{ E11 }}$. So $2b = {{ sh.left_sum }} = {{ sh.left }}$, and $b = {{ sh.b }}$:

$$
M = {{ M | tex }} \qquad E(d) = {{ sh.form }}
$$

The term with $uv$ is the **cross term**. It has the factor $2b$ because the product makes $b\,uv$ twice, once from each corner of $M$. At your shift:

$$
E({{ d4 | join(', ') }}) = {{ sh.E4_sum }} = {{ E4 }}
$$

![Your surface over the plane of shifts. The black sticks are the three measured errors, each over its shift, and the surface passes through their tops. The green stick is the error it predicts at $({{ d4 | join(', ') }})$.](figure:bowl_through_three)

Three measurements were enough, because the surface has only three numbers in it. Every other error follows from them.

## The whole factor in each corner

It is tempting to write the whole factor ${{ sh.left }}$ of the cross term into each corner:

$$
{{ sh.M_slip | tex }}
$$

This matrix counts the cross term twice. At the shift $(1, 1)$ it gives ${{ sh.E11_slip }}$, and you measured ${{ E11 }}$ there.

## Next

The cross term makes the form hard to read. Among all the shifts of one pixel, which one gives the smallest error? The formula does not show it.
