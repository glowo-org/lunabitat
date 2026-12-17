## The third step, written with the first two

The equation $\alpha\,b_1 + \beta\,b_2 = b_3$ is the system of checkpoint 1 once more, with $b_3$ in the place of $q - o$:

$$
{{ k2.eq_x }} \qquad {{ k2.eq_y }}
$$

Its solution is $\alpha = {{ k2.dep[0] }}$ and $\beta = {{ k2.dep[1] }}$. So $\alpha$ and $\beta$ are the coordinates of $b_3$ in the basis $b_1$, $b_2$, and your three steps allow this loop:

$$
{{ k2.loop }} = 0
$$

![The loop of your three steps: along $b_1$, along $b_2$, then one step backwards along $b_3$, and the walk is back at $o$.{% if k2.parts %} A short arrow is a part of a step.{% endif %}](figure:your_loop)

## One pixel, many recipes

Each step along $b_3$ is the same as $\alpha$ steps along $b_1$ and $\beta$ steps along $b_2$. So for ${{ t }}$ steps along $b_3$, take ${{ k2.t }}$ times $(\alpha, \beta)$ away from the old coordinates:

$$
r_1 = c_1 - {{ k2.t }}\,\alpha = {{ k2.r_work[0] }} = {{ k2.recipe[0] }} \qquad r_2 = c_2 - {{ k2.t }}\,\beta = {{ k2.r_work[1] }} = {{ k2.recipe[1] }}
$$

![Two walks from $o$ to your pixel $q$. Left: the coordinates of checkpoint 1, along $b_1$ and $b_2$ only. Right: your recipe, which goes along $b_3$ first, then along $b_1$ and $b_2$.](figure:two_recipes)

Nothing is special about ${{ t }}$. For every number $s$ of steps along $b_3$ there is one recipe:

$$
\begin{bmatrix} r_1 \\ r_2 \\ r_3 \end{bmatrix} = {{ k2.base | tex }} + s\,{{ k2.null | tex }}
$$

You have seen this form before. Put the three steps side by side as the columns of a matrix. A recipe is then a solution of a system with two equations and three unknowns:

$$
\begin{bmatrix} b_1 & b_2 & b_3 \end{bmatrix} r = q - o
$$

*None, One or a Line of Them* found that the solutions of such a system are one solution plus the null space of the matrix. Here the matrix has three columns and rank 2, so its null space is a line. The vector $({{ k2.null | join(', ') }})$ spans that line, and it is your loop: walk it, and you are back where you started.

## What makes a basis

A set of steps must do two jobs before every point has exactly one address.

- **Reach everything.** With too few steps this fails. Two vectors on one line reach only that line, as you saw when you dragged the arrows together.
- **Allow no loop.** With too many steps this fails. A loop can be added to any recipe, so every point gets endlessly many.

A **basis** of a space is a set of vectors that does both: the vectors are linearly independent, and their combinations give the whole space. The numbers of the one recipe of a vector are its **coordinates** in that basis.

For the plane, every basis has exactly two vectors. One vector reaches too little, and three always allow a loop. This number is the **dimension** of the plane. Space has dimension 3. The null space above, a line, has dimension 1: one vector is a basis of it.

Take one of your three steps away, and what is left is a basis again, because no two of your steps lie on one line. Each such pair gives your pixel other coordinates:

$$
q - o = {{ k2.in12 }} = {{ k2.in13 }} = {{ k2.in23 }}
$$

The pixel is the same every time. Only the grid changes.

## Two slips

- **The steps along $b_3$ are added, not taken away.** The recipe $c + {{ k2.t }}\,(\alpha, \beta)$, with ${{ t }}$ as its third number, leads to the point $({{ k2.plus_end | join(', ') }})$. It misses $q$ by $2 \cdot {{ k2.t }}\,b_3$.
- **The old coordinates are kept.** The recipe $({{ k1.c | join(', ') }}, {{ t }})$ walks to $q$ and then goes on along $b_3$: it ends at $({{ k2.same_end | join(', ') }})$.

In both cases, walking the recipe forward shows the mistake immediately.

## Next

In the plane you can see whether steps form a basis. The next checkpoint uses a basis of space, and its vectors are not steps on a board: they are lamps.
