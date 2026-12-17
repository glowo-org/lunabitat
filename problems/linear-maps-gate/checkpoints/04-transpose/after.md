## What the result shows

$$
W = (AB)^\top = B^\top A^\top = {{ show.Bt | tex }} {{ show.At | tex }} = {{ show.W | tex }}
$$

A row of the table is a point lying on its side, $p^\top$. First $B$, then $A$ sends $p$ to $ABp$. Lay that column on its side, and you get

$$
(ABp)^\top = p^\top B^\top A^\top
$$

So the table is multiplied on its right by the transpose of $AB$. A transpose reverses a product, so $B^\top$ ends up next to the table. The step that acts first still stands next to the points, now on their right.

![The patch before (dashed) and after `P @ W` (purple). The number at each purple corner is its row in `P_new`: corner $i$ of the table lands there. Red, dashed: the patch after first $A$, then $B$.](figure:rows_move)

The first row of your table is the corner $Q$. The first row of `P @ W` is $\left({{ show.ABq | join(', ') }}\right)$: the point $ABQ$, lying on its side.

Two other matrices look right but are wrong. $A^\top B^\top$ keeps the transposes in the order of the letters. It is the transpose of your $M$ from checkpoint 3, and it sends the table through first $A$, then $B$: the red patch. $AB$ itself, not transposed, fits the shapes just as well, but it sends every row through another map.

If this checkpoint was harder than it should be, the practice problem for it is *Points as Rows*.

<!-- page -->

## Two steps, four questions

You answered four questions about the two steps of one pipeline.

- Checkpoint 1 read a matrix off the points it moves. Its columns are where $e_1$ and $e_2$ land, and every other point follows them.
- Checkpoint 2 asked the same thing about a map told in words: where do $e_1$ and $e_2$ go? The direction of $y$ was part of the answer.
- Checkpoint 3 made the two steps into one product, with the first step next to the point.
- Checkpoint 4 ran them in the other order on a table of points. There the product stands on the other side of the points, transposed.

Augmentation code does all four at every training step. It picks a turn, a flip or a shear at random and builds the matrix of each. It multiplies them into one matrix, in the order it picked them, so that the image is resampled only once. And it moves the labels with the picture: keypoints and corners of boxes, stored as rows, go through `points @ M.T`.

## The block is done

With this gate passed, the block *Matrices as linear maps* is behind you.

The next block is *Linear systems, inverses and determinants*, and it starts with *Three Matches, One Affine Map*. That problem takes checkpoint 1 of this gate one step further. Here, two points and their images gave a map with no shift, and two small combinations were all you had to solve. There, three matches fix a map with a shift, and you find it by solving a system of equations by elimination.
