## The matrix changes sides

In $x'^\top F x$ the brackets can sit either way. You computed $s$ as $x'^\top (Fx)$, or in some order that amounts to it. Put them the other way:

$$
x'^\top F x = (x'^\top F)\,x
$$

$x'^\top F$ is a row. A row times $x$ is a dot product with $x$, once you know which column that row is when it stands up. The rule of checkpoint 2 answers: $(F^\top x')^\top = x'^\top F$, since transposing $F^\top$ gives $F$ back. So the row is $l^\top$ for

$$
l = F^\top x' = {{ Ft | tex }} {{ x2 | tex }} = {{ line1 | tex }}
$$

and $x'^\top F y = l \cdot y$ whatever $y$ is. With your own $x$ in the place of $y$ it must give $s$ again, and it does:

$$
l \cdot x = {{ s_by_line1 }} = {{ s }}
$$

The slip is to move $F$ to the other point as it stands, $F x' = {{ slip | tex }}$. Dotted with your $x$ that vector gives

$$
{{ t_by_slip }} = {{ t }}
$$

and not ${{ s }}$. It is $x^\top F x'$, the number of the two points with their places exchanged.

Keeping $x$ and letting $x'$ go free is the other reading of the same number, and it needs no transpose: $x'^\top F x = x' \cdot l'$ with $l' = F x = {{ line2 | tex }}$.


## The rule behind it

Nothing here was special to three entries or to points of a photo. For any matrix $A$, and vectors $x$ and $y$ of the sizes that fit,

$$
(Ax) \cdot y = x \cdot (A^\top y)
$$

because both sides are the number $x^\top A^\top y$: on the left, $(Ax)^\top = x^\top A^\top$ by the rule of checkpoint 2.

**A matrix moves from one side of a dot product to the other by being transposed.** This is the most useful way to think of $A^\top$. It is the matrix that does on the far side of a dot product what $A$ does on the near side.

A matrix that equals its own transpose is called **symmetric**, and it can change sides as it stands. Your $F$ is not symmetric, which is why it mattered where it stood.

<!-- page -->

## What vision does with this number

Take two photos of one scene from two places. A point $x$ of the first photo and a point $x'$ of the second **match** when they are pictures of the same point of the scene. For such a pair of photos there is a matrix $F$ with three rows and three columns, the **fundamental matrix**, for which every match satisfies

$$
x'^\top F x = 0
$$

This is the **epipolar constraint**. It is the number of this checkpoint, required to be zero.

Now read it as you just did. With $l = F^\top x'$ the constraint says $l \cdot x = 0$, and in homogeneous coordinates that means "the point $x$ lies on the line $l$". So a point $x'$ of the second photo does not tell you where its match is in the first, but it confines it to a line there, the **epipolar line** $F^\top x'$. The other way round, a point $x$ of the first photo confines its match to the line $F x$ of the second.

One matrix serves both photos, and the transpose is what tells them apart: $F x$ is a line of the second photo, $F^\top x'$ a line of the first. Code that draws the lines of one photo in the other has the bug of this checkpoint, and it shows as lines that pass nowhere near the matches.

Where $F$ comes from is the subject of epipolar geometry, and not of this problem. *Fundamental Matrix from Point Matches* estimates it from matches alone.

## Next

One product is left: a matrix with its own transpose.
