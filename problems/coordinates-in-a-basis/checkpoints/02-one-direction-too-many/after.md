## One pixel, many recipes

Your third step is a walk along the first two, so the three steps allow a loop:

$$
b_3 = {{ k2.third }} \qquad \text{or} \qquad {{ k2.loop }} = 0
$$

One step along $b_3$ does the work of $\alpha$ steps along $b_1$ and $\beta$ steps along $b_2$. So for ${{ t }}$ steps along $b_3$, take ${{ k2.t }}$ times $(\alpha, \beta)$ away from the old coordinates:

$$
r_1 = c_1 - {{ k2.t }}\,\alpha = {{ k2.r_work[0] }} = {{ k2.recipe[0] }} \qquad r_2 = c_2 - {{ k2.t }}\,\beta = {{ k2.r_work[1] }} = {{ k2.recipe[1] }}
$$

The slip is to leave $c_1$ and $c_2$ as they were: that walk ends at $q + {{ k2.t }}\,b_3$.

![Two walks from $o$ to your pixel $q$. Left: the coordinates of checkpoint 1. Right: your recipe, which goes along $b_3$ first.](figure:two_recipes)

Nothing is special about ${{ t }}$. Every number $s$ of steps along $b_3$ has its recipe:

$$
\begin{bmatrix} r_1 \\ r_2 \\ r_3 \end{bmatrix} = {{ k2.base | tex }} + s\,{{ k2.null | tex }}
$$

This is the line of solutions of *None, One or a Line of Them*: one solution plus the [null space](concept:rank-nullspace) of the matrix with the columns $b_1$, $b_2$, $b_3$. Your loop spans that null space.

## What makes a basis

A set of steps gives every point exactly one address when it does two jobs.

- **It reaches everything.** Two steps on one line do not: they reach only that line.
- **It allows no loop.** A loop can be added to any recipe, so every point gets endlessly many.

A **basis** of a space is a set of vectors that does both: they are linearly independent, and their combinations give the whole space.

Every basis of the plane has exactly two vectors: one reaches too little, and three always allow a loop. This number is the **dimension** of the plane. Space has dimension 3.

Any two of your three steps are a basis, and each pair gives your pixel other coordinates:

$$
q - o = {{ k2.in12 }} = {{ k2.in13 }} = {{ k2.in23 }}
$$

A change of basis leaves the vector where it is. Only its coordinates change.

## Next

The next checkpoint uses a basis of space, and its vectors are not steps on a board: they are lamps.
