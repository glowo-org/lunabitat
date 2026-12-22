## The second rotation turns the first translation

Follow a point $X$ through a motion 1, then a motion 2. The first puts it at $R_1 X + t_1$. The second takes that whole point, shift included:

$$
R_2\,(R_1 X + t_1) + t_2 = R_2 R_1\,X + (R_2\,t_1 + t_2)
$$

That is one rotation and one translation, so two rigid motions in a row make one. The product of the matrices says the same. You can multiply their blocks as if they were numbers, row times column, as long as you keep the order of the factors:

$$
\begin{bmatrix} R_2 & t_2 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_1 & t_1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_2 R_1 & R_2\,t_1 + t_2 \\ 0 & 1 \end{bmatrix}
$$

## Your motions

{% if chain.stated3 == "words" -%}
Your point is moved first by ${{ chain.first3 }}$, so ${{ chain.first3 }}$ stands on the right: $M = {{ chain.last3 }}{{ chain.first3 }}$.
{%- else -%}
The first line of the program acts first, so its motion stands on the right: $M = {{ chain.last3 }}{{ chain.first3 }}$.
{%- endif %}

$$
R = R_{{ chain.last3 }}\,R_{{ chain.first3 }} = {{ chain.show.R_last3 | tex }} {{ chain.show.R_first3 | tex }} = {{ chain.show.R3 | tex }}
$$

$$
t = R_{{ chain.last3 }}\,t_{{ chain.first3 }} + t_{{ chain.last3 }} = {{ chain.show.turned3 | tex }} + {{ chain.show.t_last3 | tex }} = {{ chain.show.t3 | tex }}
$$

![$t_{{ chain.first3 }}$ (faint, dashed) turned by $R_{{ chain.last3 }}$, then $t_{{ chain.last3 }}$ added: together they make $t$ (green).](figure:translation)

The common slip is the plain sum $t_A + t_B = ({{ chain.show.t_sum | join(", ") }})$. It forgets that $t_{{ chain.first3 }}$ is already part of where the point is when $R_{{ chain.last3 }}$ comes, so it turns with the point.

In the other order, ${{ chain.first3 }}{{ chain.last3 }}$, both blocks would be different. In the plane, two rotations about the origin can be swapped; in space, usually not.

## Next

Now take one point through the same two motions.
