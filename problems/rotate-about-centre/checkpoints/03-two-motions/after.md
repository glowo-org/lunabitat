## The product, block by block

You can multiply a matrix cut into blocks as if its blocks were numbers, row times column, as long as each product of two blocks keeps its factors in their order. Take a motion 1 that acts first and a motion 2 that acts second:

$$
\begin{bmatrix} R_2 & t_2 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_1 & t_1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_2 R_1 & R_2\,t_1 + t_2 \\ 0 & 1 \end{bmatrix}
$$

The top left block is the row $(R_2,\ t_2)$ times the column $(R_1,\ 0)$. The top right block is the same row times the column $(t_1,\ 1)$. The last row gives a row of zeros and a 1 again. That is why two rigid motions in a row make one rigid motion.

{% if chain.stated3 == "words" -%}
Your point is moved first by ${{ chain.first3 }}$, so ${{ chain.first3 }}$ stands on the right, next to the point: $M = {{ chain.last3 }}{{ chain.first3 }}$.
{%- else -%}
Put the first line of the program into the second: `Z = {{ chain.last3 }} @ ({{ chain.first3 }} @ X)`, and that is $({{ chain.last3 }}{{ chain.first3 }})X$. So $M = {{ chain.last3 }}{{ chain.first3 }}$: the motion of the first line stands on the right, next to the point.
{%- endif %} With ${{ chain.first3 }}$ as motion 1 and ${{ chain.last3 }}$ as motion 2:

$$
R = R_{{ chain.last3 }}\,R_{{ chain.first3 }} = {{ chain.show.R_last3 | tex }} {{ chain.show.R_first3 | tex }} = {{ chain.show.R3 | tex }}
$$

$$
t = R_{{ chain.last3 }}\,t_{{ chain.first3 }} + t_{{ chain.last3 }} = {{ chain.show.turned3 | tex }} + {{ chain.show.t_last3 | tex }} = {{ chain.show.t3 | tex }}
$$

## Why one translation gets turned

Follow a point $X$. The first motion puts it at $R_1 X + t_1$. The second motion takes that whole point, shift included:

$$
R_2\,(R_1 X + t_1) + t_2 = R_2 R_1\,X + R_2\,t_1 + t_2
$$

When the second rotation comes, $t_1$ is already part of where the point is, so it turns with the rest. Here $t_{{ chain.first3 }} = ({{ chain.show.t_first3 | join(", ") }})$ became $R_{{ chain.last3 }}\,t_{{ chain.first3 }} = ({{ chain.show.turned3 | join(", ") }})$. The translation $t_2$ comes after the last rotation, so nothing turns it.

![$t_{{ chain.first3 }}$ (faint, dashed) turned by $R_{{ chain.last3 }}$, then $t_{{ chain.last3 }}$ added: together they make $t$ (green).](figure:translation)

The plain sum $t_A + t_B = ({{ chain.show.t_sum | join(", ") }})$ forgets this. It would be right only if the second rotation left the first translation as it was, and yours does not.

## The other order

The same two matrices multiplied the other way round would differ from yours in both blocks. In the plane, checkpoint 1 said, two rotations about the origin can be swapped, and only the translations would tell the two orders apart. In space, the rotations themselves cannot be swapped. Look at the card with the F, turned by your two rotations in the two orders:

![Your order: first $R_{{ chain.first3 }}$, then $R_{{ chain.last3 }}$.](figure:turns_yours)

![The other order: first $R_{{ chain.last3 }}$, then $R_{{ chain.first3 }}$. The card ends up lying another way.](figure:turns_swapped)

You can try this with a book: give it a quarter turn about its spine, then a quarter turn about its bottom edge. Start again and do the two turns in the other order. The book ends up lying in two different ways.

## Checkpoint 2, once more

$T(c)\,R\,T(-c)$ was this formula used twice, on blocks of the plane. In $R\,T(-c)$, the shift $-c$ acts first and the rotation after it, so the shift is turned: the column is $-Rc$. In $T(c)$ times that, the shift $c$ acts last and nothing turns it: the column is $c - Rc$. The two shifts did not cancel, because one of them stood on the far side of a rotation and the other did not.

## Next

Now take one point through the same two motions.
