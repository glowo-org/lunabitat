## Two zeros and a smaller system

$$
M_1 = {{ show.M1 | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }}
$$

The first row has not moved. Below it the first column is zero: the second and third equations no longer hold $a$ (nor $d$, in the other system). What they still hold stands in the lower right corner,

$$
{{ show.block | tex }}
$$

and that is a system of two equations in the two unknowns that are left. One step of elimination has made a problem with three unknowns into a problem with two.

## What the step does to a row

Take row 2. With $\ell_{21} = {{ show.l21_work }} = {{ show.l21 }}$, the step is

$$
{{ show.row2_work }}
$$

Three things can slip in it.

- **The whole row changes.** The zero in front is what the step is for, but the two entries behind it belong to the same subtraction. Write the zero and leave the rest of the row as it was, and the row is no longer an equation that your map satisfies.
- **The multiplier is what gets subtracted.** {% if show.negative %}Your ${{ show.negative.name }} = {{ show.negative.value }}$ is negative. Subtracting ${{ show.negative.value }}$ times a row comes to adding ${{ show.negative.size }}$ times that row, and the multiplier is still ${{ show.negative.value }}$, not ${{ show.negative.size }}$.{% else %}Both of yours are positive. Had the entry to clear and the pivot had opposite signs, the multiplier would have been negative, and subtracting a negative multiple of a row comes to adding. The multiplier keeps its minus sign all the same.{% endif %} Checkpoint 4 uses the multipliers again, signs included.
- **The entry over the pivot.** The entry to clear goes on top and the pivot underneath. With the fraction the other way up, the subtraction does not leave a zero.

## Next

The first column is done, and the first row with it. In the corner of four numbers, one entry is left to clear.
