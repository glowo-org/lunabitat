## The matrix changes sides

In $x'^\top F x$ you may put the brackets either way. You computed $s$ as $x'^\top (Fx)$, or in another order that gives the same number. Now put them the other way:

$$
x'^\top F x = (x'^\top F)\,x
$$

$x'^\top F$ is a row. A row times $x$ is a dot product with $x$. To write it as one, stand the row up as a column: which column is it? The rule of checkpoint 2 tells you: $(F^\top x')^\top = x'^\top F$, because $F^\top$ transposed is $F$ again. So the row is $l^\top$, with

$$
l = F^\top x' = {{ Ft | tex }} {{ x2 | tex }} = {{ line1 | tex }}
$$

and $x'^\top F y = l \cdot y$ for every $y$. Put your own $x$ in the place of $y$, and you must get $s$ again. You do:

$$
l \cdot x = {{ s_by_line1 }} = {{ s }}
$$

Read in homogeneous coordinates, $l$ is a line, like $F x$. It is a line of the **first** photo: the line that $x'$ gives there, just as $F x$ is the line that $x$ gives in the second photo.

![First photo: the line $l = F^\top x'$ (green) and your $x$, which is not on it, since $l \cdot x = s$ is not 0.{% if slip_is_line %} Red, dashed: the line $F x'$ of the mistake below.{% endif %} Second photo: the line $F x$ and your $x'$.{% if near_after %} Where a point looks as if it lies on a line, it is in fact a little off it.{% endif %}](figure:both_lines)

The mistake is to move $F$ to the other point without transposing it: $F x' = {{ slip | tex }}$. Dotted with your $x$, that vector gives

$$
{{ t_by_slip }} = {{ t }}
$$

and not ${{ s }}$. It is $x^\top F x'$: the number of the two points with their places swapped.{% if not slip_is_line %} Here $F x'$ is not even a line of the photo: its first two entries are 0.{% endif %}{% if t_zero %} Here the wrong line even passes through your $x$, as if the two points matched. They do not: $s$ is not 0.{% endif %}

If you keep $x$ and let $x'$ change instead, you get the other reading of the same number, and it needs no transpose: $x'^\top F x = x' \cdot l'$ with $l' = F x = {{ line2 | tex }}$.

## The rule behind it

Nothing here needed three entries, or points of a photo. For any matrix $A$, and vectors $x$ and $y$ of sizes that fit,

$$
(Ax) \cdot y = x \cdot (A^\top y)
$$

because both sides are the number $x^\top A^\top y$. On the left, $(Ax)^\top = x^\top A^\top$ by the rule of checkpoint 2.

**A matrix moves from one side of a dot product to the other by being transposed.** This is the most useful way to think of $A^\top$: it does on the far side of a dot product what $A$ does on the near side.

A matrix that equals its own transpose is called **symmetric**. It can change sides without being transposed. Your $F$ is not symmetric, and that is why it mattered where it stood.

<!-- page -->

## What vision does with this number

A point $x$ of the first photo and a point $x'$ of the second **match** when they are pictures of the same point of the scene. Every match satisfies

$$
x'^\top F x = 0
$$

This is the **epipolar constraint**, and it is the number of this checkpoint, required to be zero. The lines $F x$ and $F^\top x'$ are called **epipolar lines**.

Read it in both directions:

- Keep $x$: the match $x'$ lies on the line $F x$ of the second photo.
- Keep $x'$: the match $x$ lies on the line $F^\top x'$ of the first photo.

One matrix serves both photos, and the transpose tells them apart. Code that wants the line of $x'$ in the first photo and computes $F x'$ instead of $F^\top x'$ has the bug of this checkpoint. You see it as lines that usually pass nowhere near the matches.

Where $F$ comes from is the subject of epipolar geometry, not of this problem. *Fundamental Matrix from Point Matches* estimates it from matches alone.

## Next

One product is left: a matrix with its own transpose.
