## Two zeros and a smaller system

![Your first step. Left: $M$, with the pivot (blue) and the entries to clear (orange). Right: $M_1$. Below the pivot there are now two zeros, and the purple corner is what is left to solve.](figure:first_step)

$$
M_1 = {{ show.M1 | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }}
$$

Look at $M_1$. The first row has not moved. Below it, the first column is zero: the second and third equations no longer hold $a$ (or $d$, in the other system).

What is left of rows 2 and 3 is the purple corner,

$$
{{ show.block | tex }}
$$

and that is a system of two equations in the two unknowns that are left. One step has turned a problem with three unknowns into a problem with two.

## What the step does to a row

Take row 2. Its multiplier is $\ell_{21} = {{ show.l21_work }} = {{ show.l21 }}$, and the step is

$$
{{ show.row2_work }}
$$

Three things can go wrong here.

- **The whole row changes.** The step is there to put a zero in column 1, but it changes the other two entries of the row as well. If you write the zero and copy the rest of the row from $M$, the row is no longer an equation that your map satisfies.
- **The multiplier is what you subtract.** {% if show.negative %}Your ${{ show.negative.name }} = {{ show.negative.value }}$ is negative. Subtracting ${{ show.negative.value }}$ times a row is the same as adding ${{ show.negative.size }}$ times that row, but the multiplier is still ${{ show.negative.value }}$, not ${{ show.negative.size }}$.{% else %}Both of yours are positive. When the entry to clear and the pivot have opposite signs, the multiplier is negative, and subtracting a negative multiple of a row is the same as adding. Even so, the multiplier keeps its minus sign.{% endif %} You will use the multipliers again later, signs included.
- **Which number goes on top.** The multiplier is the entry to clear divided by the pivot: the entry to clear on top, the pivot underneath. With the fraction upside down, the subtraction does not leave a zero.

## Next

The first column is done, and the first row with it. In the purple corner, one entry is left to clear.
