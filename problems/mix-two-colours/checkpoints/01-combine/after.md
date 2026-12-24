## Each coefficient belongs to its vector

You took {{ alpha | abs }} steps {{ "along" if alpha > 0 else "backwards along" }} $u$ and {{ beta | abs }} steps {{ "along" if beta > 0 else "backwards along" }} $v$, and you stopped at

$$
p = {{ expr }} = {{ combo | tex }}
$$

![Your walk to $p$, on the cells that $u$ and $v$ draw. Dashed: along $v$ first.{% if thin %} Your $u$ and $v$ lie almost on one line, so the cells are long and thin.{% endif %}](figure:your_walk)

You may walk along $v$ first: you go round the other side of the same parallelogram, and end at the same $p$. But each coefficient stays with its vector, together with its sign. Give ${{ alpha }}$ to $v$ and ${{ beta }}$ to $u$, and you end somewhere else:

$$
{{ expr_swapped }} = {{ combo_swapped | tex }}
$$

## Next

The same two arrows, and a point you did not walk to. Can $u$ and $v$ reach it, and with which coefficients?
