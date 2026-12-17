## Where you ended up

You took {{ alpha | abs }} steps {{ "along" if alpha > 0 else "backwards along" }} $u$ and {{ beta | abs }} steps {{ "along" if beta > 0 else "backwards along" }} $v$, and you stopped at

$$
p = {{ expr }} = {{ combo | tex }}
$$

![Your walk to $p$, on the cells that $u$ and $v$ draw. Dashed: the other way round, along $v$ first. It ends at the same $p$.](figure:your_walk)

Look at the two routes in the picture. They go round the same parallelogram, so **the order does not matter**. The entries are plain numbers, and numbers add in any order.

**Each coefficient belongs to its vector.** Give ${{ alpha }}$ to $v$ and ${{ beta }}$ to $u$, and you walk somewhere else:

$$
{{ expr_swapped }} = {{ combo_swapped | tex }}
$$

![In red, the walk with the two coefficients swapped. It does not end at $p$.](figure:swapped)

A minus sign belongs to its vector in the same way. When a combination comes out wrong, check the signs first.
{% if thin %}
Your $u$ and $v$ lie almost on one line, so the cells are long and thin, and a walk to a nearby point can go a long way out and back.
{% endif %}
## The question behind it

Other coefficients take you to other points. All the points that $u$ and $v$ can reach together, with any coefficients at all (fractions and negative numbers too), are called the **span** of $u$ and $v$.

Your $p$ is in the span: you have just walked there. Is some other point in the span too? That is a harder question, because nobody gives you the coefficients.

## Next

The same two arrows, and a point you did not walk to. Can $u$ and $v$ reach it, and with which coefficients?
