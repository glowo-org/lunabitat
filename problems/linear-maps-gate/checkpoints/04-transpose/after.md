## What the result shows

$$
W = (AB)^\top = B^\top A^\top = {{ show.Bt | tex }} {{ show.At | tex }} = {{ show.W | tex }}
$$

A row of the table is a point lying on its side, $p^\top$. First $B$, then $A$ sends $p$ to $ABp$, and that column laid on its side is

$$
(ABp)^\top = p^\top B^\top A^\top
$$

So the table is multiplied on its right by the transpose of $AB$. A transpose reverses a product, which puts $B^\top$ next to the table: the step that acts first still stands next to the points, now on their other side.

The first row of your table is the corner $Q$, and the first row of `P @ W` is $\left({{ show.ABq | join(', ') }}\right)$: the point $ABQ$, lying on its side.

Two matrices come close and are wrong. $A^\top B^\top$, the transposes in the order of the letters, is the transpose of your $M$ from checkpoint 3: it sends the table through first $A$, then $B$. And $AB$ itself, untransposed, fits the shapes just as well and sends every row through another map.

If this checkpoint cost you more than it should, the practice problem for it is *Points as Rows*.

<!-- page -->

## Two steps, four pieces

The four checkpoints did four things to the two steps of one pipeline. Checkpoint 1 read a matrix off the points it moves: its columns are where the two basis vectors land, and every other point follows them. Checkpoint 2 asked the same question, where $e_1$ and $e_2$ go, of a map told in words, and the direction of $y$ was part of the answer. Checkpoint 3 made the two steps into one product, with the first step next to the point. Checkpoint 4 ran them in the other order on a table of points, where the product stands on the other side, transposed.

Augmentation code does all four at every training step. It draws a turn, a flip or a shear at random and builds the matrix of each. It multiplies them into one matrix, in the order it drew, so that the image is resampled only once. And it sends the labels through the same map as the picture: keypoints and corners of boxes, kept as rows, go through `points @ M.T`.

## The block is done

With this gate accepted, the block *Matrices as linear maps* is behind you.

The next block is *Linear systems, inverses and determinants*, and it starts with *Three Matches, One Affine Map*. It takes checkpoint 1 of this gate one step further. Here two points and their images gave a map with no shift, and two small combinations were all there was to solve. There three matches fix a map with a shift, and finding it means solving a system of equations by elimination.
