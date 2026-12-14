## Two pivots

$$
R = {{ show.R | tex }}
$$

The pivots stand in columns {{ show.pivot_columns }}, and the last row is zero.{% if swap %} Your first line has no $x$ in it, so column 1 offered row 1 no pivot, and two rows had to change places before anything else.{% endif %}{% if mode == "parallel" %} Column 2 got no pivot: once row 1 had cleared column 1, it had cleared column 2 with it, and the search went on in column 3.{% endif %}

The number of pivots of $R$ is the **rank** of the matrix. Your $A$ has rank 2.

## Three lines, two of them independent

A row of zeros means that one of the three equations said nothing new. Which one, and why, can be checked on the lines themselves:

$$
l_3 = {{ show.dependency }}
$$

Try it entry by entry. The third line is a combination of the first two. So a vector $p$ with $l_1 \cdot p = 0$ and $l_2 \cdot p = 0$ has $l_3 \cdot p = 0$ for free, and the third equation rules out nothing that the first two allow.

Nobody told the elimination this. It subtracted rows from rows until one of them was used up. The rank counts the equations that are **independent**, which the eye cannot do on $A$ as it is handed over: there all three rows look equally full.

## Three ways to stop too early

- **Zeros below the pivots only.** That is where *Three Matches, One Affine Map* stopped. With the pivots scaled to 1 it gives

$$
{{ show.E | tex }}
$$

which is an echelon form, but not the reduced one: condition 4 wants zeros above each pivot as well.

- **Pivots left as they came.** Clear every column and never divide a row, and you are at

$$
{{ show.G | tex }}
$$

It has the same solutions, but condition 2 wants each pivot to be 1. Without it there would be no single form to end at.

- **Three rows, so three pivots.** The identity matrix is the reduced form of a matrix whose three rows are independent. For such a matrix $Ap = 0$ leaves only $p = (0, 0, 0)$, which is no pixel. Yours has a row to spare.

## Next

$R$ has the same solutions as $A$, and it is built to be read. The next checkpoint reads it.
