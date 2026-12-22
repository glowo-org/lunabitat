## The matrix changes sides

$$
l = F^\top x' = {{ Ft | tex }} {{ x2 | tex }} = {{ line1 | tex }}
$$

In $x' \cdot (F y)$ the matrix stands with $y$. In $(F^\top x') \cdot y$ it stands with $x'$. **A matrix moves from one side of a dot product to the other by being transposed.**

Why? In $x'^\top F y$ you may move the brackets: it is $(x'^\top F)\,y$, a row times $y$. So that row is $l^\top$. Transpose it, and the order is reversed, as in checkpoint 2: $l = (x'^\top F)^\top = F^\top x'$.

Put your own $x$ in the place of $y$, and you get $s$ again:

$$
l \cdot x = {{ s_by_line1 }} = {{ s }}
$$

The same works for any matrix $A$, and vectors $x$ and $y$ of sizes that fit:

$$
(Ax) \cdot y = x \cdot (A^\top y)
$$

because both sides are the number $x^\top A^\top y$.

## One matrix, two photos

$F x$ is the line that $x$ gives in the second photo. $l = F^\top x'$ is the line that $x'$ gives in the **first** one. The same $F$ serves both, and the transpose says which photo you are in.

![First photo: your $x$ and the line $l = F^\top x'$ (green){% if slip_is_line %}, with the line $F x'$ of the mistake below (red, dashed){% endif %}. Second photo: the line $F x$ and your $x'$.{% if near_after %} Where a point looks as if it lies on a line, it is a little off it.{% endif %}](figure:both_lines)

The mistake is to move $F$ to the other point without transposing it. That gives $F x' = ({{ slip | join(', ') }})$, and its dot product with your $x$ is

$$
{{ t_by_slip }} = {{ t }}
$$

and not ${{ s }}$.

## Next

One product is left: a matrix with its own transpose.
