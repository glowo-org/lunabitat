---
title: Three lines
kind: answer
fields: [R]
label_R: "The reduced row echelon form $R$ of $A = {{ A | tex }}$, entry by entry as you would write it on paper: three rows of three boxes"
---
## Lines as rows

*Normals, Areas and Lines Through Points* wrote a pixel $(x, y)$ as the vector $p = (x, y, 1)$ and the line $a x + b y + c = 0$ as the vector $l = (a, b, c)$. The pixel lies on the line exactly when $l \cdot p = 0$.

A line detector has run on one frame of a road camera, and it reports three lane markings:

$$
\begin{aligned} l_1 &: \quad {{ eqs[0] }} \\ l_2 &: \quad {{ eqs[1] }} \\ l_3 &: \quad {{ eqs[2] }} \end{aligned}
$$

Stack the three vectors as the rows of a matrix:

$$
A = {{ A | tex }}
$$

A matrix times a vector is one dot product for each row (*Where the Basis Lands*). So $A p$ holds $l_1 \cdot p$, $l_2 \cdot p$ and $l_3 \cdot p$, and

$$
A p = 0
$$

says that $p$ is on all three lines. These are three equations for the three entries of $p$. "Three equations, three unknowns" sounds like exactly one answer, but that count is too crude. How many vectors solve a system depends on how many of its equations say something new, and elimination is what counts them.

## Elimination, carried to the end

In *Three Matches, One Affine Map* the elimination stopped at an upper-triangular matrix, no two rows changed places, and no row was rescaled. That was enough there, because every pivot was different from zero. Here a zero in the place of a pivot is the very thing to look for. So the elimination gets more freedom, and one fixed place to end.

Three **row operations** are allowed, in any order and as often as you like:

- exchange two rows;
- multiply a row by a number that is not zero;
- subtract a multiple of one row from another row.

None of them changes the solutions. A vector $p$ that all the rows send to 0 before an operation is sent to 0 by all the rows after it. And each operation can be undone by another one of the three, so no new solution comes in either.

A matrix is in **reduced row echelon form** when

1. its rows of zeros, if it has any, are at the bottom;
2. in every other row, the first entry that is not zero is a 1: the **pivot** of the row;
3. each pivot stands further to the right than the pivot of the row above it;
4. a pivot is the only entry of its column that is not zero.

Row operations bring every matrix to such a form, and to one only: whichever order you work in, you end with the same matrix. It is called the reduced row echelon form *of* the matrix, and written $R$.

One way to get there goes through the columns from the left. Start in row 1 and column 1.

- Look down the current column, from the current row to the bottom, for an entry that is not zero.
- If there is none, this column gets no pivot. Go on to the next column, and stay in the same row.
- If there is one, bring it into the current row by an exchange, unless it is there already. Divide the row by that entry, which makes the pivot 1. Then subtract multiples of the row from every other row, above and below, until the rest of the column is zero. Go on to the next row and the next column.

<!-- page -->

## Example

Other numbers, and a matrix of another shape:

$$
\begin{bmatrix} 0 & 0 & 1 & 1 \\ 2 & 4 & 2 & 8 \\ 4 & 8 & 0 & 12 \end{bmatrix}
$$

Column 1. Row 1 holds a 0 there and row 2 a 2: exchange rows 1 and 2. Divide the new row 1 by 2, then subtract 4 times it from row 3.

$$
\begin{bmatrix} 1 & 2 & 1 & 4 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & -4 & -4 \end{bmatrix}
$$

Column 2, from row 2 down: both entries are 0, so this column gets no pivot. Column 3, still from row 2: the entry is a 1 already. Subtract row 2 from row 1, and add 4 times row 2 to row 3.

$$
\begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

No row is left to work in, and all four conditions hold. The pivots stand in columns 1 and 3.

## Task

Bring your matrix

$$
A = {{ A | tex }}
$$

to its reduced row echelon form $R$.

## What to submit

$R$, entry by entry as you would write it on paper: the form shows three rows of three boxes, and every box is filled, zeros too.
