---
title: Three lines
kind: answer
fields: [R]
label_R: "The reduced row echelon form $R$ of $A = {{ A | tex }}$, entry by entry as you would write it on paper: three rows of three boxes"
---
## Lines as rows

A line detector has run on one frame of a road camera, and it reports three lane markings:

$$
\begin{aligned} l_1 &: \quad {{ eqs[0] }} \\ l_2 &: \quad {{ eqs[1] }} \\ l_3 &: \quad {{ eqs[2] }} \end{aligned}
$$

![Your three lines in the image, $y$ down. The picture has no numbers on purpose: where the lines meet is what you will compute.](figure:your_lines)

As in *Normals, Areas and Lines Through Points*, write a pixel $(x, y)$ as the vector $p = (x, y, 1)$ and the line $a x + b y + c = 0$ as the vector $l = (a, b, c)$. The pixel is on the line exactly when $l \cdot p = 0$.

Now stack the three line vectors as the rows of a matrix:

$$
A = {{ A | tex }}
$$

A matrix times a vector is one dot product for each row (*Where the Basis Lands*). So $A p$ holds $l_1 \cdot p$, $l_2 \cdot p$ and $l_3 \cdot p$, and the equation

$$
A p = 0
$$

says that $p$ is on all three lines. That is three equations for the three entries of $p$. "Three equations, three unknowns" sounds like exactly one answer, but you saw in the opening of this problem that this count is too crude. What matters is how many of the equations say something new, and elimination counts them.

## Row operations move lines, not points

In *Three Matches, One Affine Map* you stopped elimination at an upper-triangular matrix: no two rows changed places, and no row was rescaled. That was enough there, because every pivot was different from zero. Here, a zero where a pivot should be is exactly what you are looking for. So now you may also exchange and rescale rows, and you always end at the same matrix.

You may use three **row operations**, in any order and as often as you like:

- exchange two rows;
- multiply a row by a number that is not zero;
- subtract a multiple of one row from another row.

None of them changes the solutions. Look at what they do to lines. Take three lines through the point $(2, 3)$:

$$
x + 2y - 8 = 0 \qquad 2x + y - 7 = 0 \qquad x - 2y + 4 = 0
$$

Subtract 2 times the first row from the second: $(2, 1, -7) - 2\,(1, 2, -8) = (0, -3, 9)$. That is the line $-3y + 9 = 0$, or $y = 3$. It is a different line, but it still passes through $(2, 3)$. Subtract the first row from the third, and you get $(0, -4, 12)$: the same line $y = 3$ again.

![The example. Left: three lines through $(2, 3)$. Middle: after column 1 is cleared, rows 2 and 3 are both the line $y = 3$. Right: the reduced form, the lines $x = 2$ and $y = 3$. Every step keeps the point $(2, 3)$.](figure:row_operations)

A row operation swaps a line for another line through the same points. A point on all the old lines is on all the new ones. And each operation can be undone by another row operation, so no new point comes in either.

<!-- page -->

## Where elimination ends

A matrix is in **reduced row echelon form** when

1. its rows of zeros, if it has any, are at the bottom;
2. in every other row, the first entry that is not zero is a 1: the **pivot** of the row;
3. each pivot stands further to the right than the pivot of the row above it;
4. a pivot is the only entry of its column that is not zero.

Row operations bring every matrix to such a form, and to only one: whichever order you work in, you end with the same matrix. It is called the reduced row echelon form *of* the matrix, and it is written $R$.

One way to get there goes through the columns from the left. Start in row 1 and column 1.

- Look down the current column, from the current row to the bottom, for an entry that is not zero.
- If there is none, this column gets no pivot. Go on to the next column, and stay in the same row.
- If there is one, bring it into the current row by an exchange, unless it is there already. Divide the row by that entry, so that the pivot is 1. Then subtract multiples of the row from every other row, above and below, until the rest of the column is zero. Go on to the next row and the next column.

## Example

Here is a matrix with other numbers and another shape:

$$
\begin{bmatrix} 0 & 0 & 1 & 1 \\ 2 & 4 & 2 & 8 \\ 4 & 8 & 0 & 12 \end{bmatrix}
$$

Column 1. Row 1 has a 0 there and row 2 has a 2, so exchange rows 1 and 2. Divide the new row 1 by 2, then subtract 4 times it from row 3:

$$
\begin{bmatrix} 1 & 2 & 1 & 4 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & -4 & -4 \end{bmatrix}
$$

Column 2, from row 2 down: both entries are 0, so this column gets no pivot. Column 3, still from row 2: the entry is already a 1. Subtract row 2 from row 1, and add 4 times row 2 to row 3:

$$
\begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

No row is left to work in, and all four conditions hold. The pivots are in columns 1 and 3.

## Task

Bring your matrix

$$
A = {{ A | tex }}
$$

to its reduced row echelon form $R$.

## What to submit

$R$, entry by entry as you would write it on paper: the form shows three rows of three boxes, and every box is filled, zeros too.
