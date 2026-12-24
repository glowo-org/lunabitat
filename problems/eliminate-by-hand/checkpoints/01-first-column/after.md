## A smaller system is left

![Your first step. Below the pivot (blue) there are now two zeros, and the purple corner is what is left to solve.](figure:first_step)

The second and third equations no longer hold the first unknown. What is left of them, the purple corner, is a system of two equations in two unknowns. One step has turned a problem with three unknowns into a problem with two.

## The whole row changes

The multiplier of row 2 is $\ell_{21} = {{ show.l21_work }} = {{ show.l21 }}$, and the step is

$$
{{ show.row2_work }}
$$

You make the step for the zero in column 1, but it changes the other two entries as well. The slip is to write the zero and copy the rest of the row from $M$. Then the row is no longer an equation that your map satisfies.

The multiplier of row 3 is ${\ell_{31} = {{ show.l31 }}}$. Keep both multipliers, signs included: you will use them again.{% if show.negative %} Your ${{ show.negative.name }}$ is negative, and it stays ${{ show.negative.value }}$, even if you wrote the step as adding ${{ show.negative.size }}$ times row 1.{% endif %}

## Next

In the purple corner, one entry is left to clear.
