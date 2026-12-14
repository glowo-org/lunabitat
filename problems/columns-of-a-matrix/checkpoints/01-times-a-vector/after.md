## What the columns are

The vector $e_{{ k }}$ asked for {% if k == 1 %}one step along the first arrow and no step along the second{% else %}no step along the first arrow and one step along the second{% endif %}:

$$
A e_{{ k }} = {{ ek[0] }}\,a_1 + {{ ek[1] }}\,a_2 = {{ (a1 if k == 1 else a2) | tex }}
$$

So the answer is column {{ k }} of $A$, unchanged. In the same way, $e_{{ other }}$ (one step {% if other == 1 %}to the right{% else %}up{% endif %}) gives the other column, ${{ other_column | tex }}$.

The vectors $e_1 = (1, 0)$ and $e_2 = (0, 1)$ take one step along each axis. They are called the **standard basis vectors** of the plane. With them, the columns of a matrix get a meaning:

- column 1 is where $A$ sends $e_1$;
- column 2 is where $A$ sends $e_2$.

"Sends" is the right word. Multiplying by $A$ is a **map**: a vector goes in, and another vector comes out.

## What happens to every other vector

Your $x$ is also a walk. It goes along the two basis vectors, and its entries are the coefficients:

$$
x = {{ x_on_basis }}
$$

Now look at what you computed:

$$
A x = {{ x_on_columns }} = {{ Ax | tex }}
$$

The coefficients are the same. Only the arrows changed: $a_1$ replaced $e_1$, and $a_2$ replaced $e_2$.

![Left: the walk to $x$ on the unit squares of $e_1$ and $e_2$. Right: the same walk on the parallelograms of $a_1$ and $a_2$ ends at $Ax$.](figure:same_recipe)

This is all a matrix does. It moves the two basis vectors, and every other vector moves with them: the same walk, on the moved arrows. The unit squares of the grid become parallelograms, and $Ax$ is at the same place among the parallelograms as $x$ was among the squares: {{ x[0] | abs }} {{ "steps" if x[0] > 0 else "steps backwards" }} along $a_1$, then {{ x[1] | abs }} {{ "steps" if x[1] > 0 else "steps backwards" }} along $a_2$.
{% if thin_a %}
Your two columns lie almost on one line, so your map squashes the sheet: the parallelograms are very thin. A later problem, *Undoing a Warp*, measures how much a map squashes.
{% endif %}
## Try it

Below is your $A$ again, this time on the whole plane. The blue arrow is $a_1$, the place where $e_1$ lands. The orange arrow is $a_2$, the place where $e_2$ lands. The matrix under the picture shows their coordinates as its two columns.

Drag the tip of an arrow and watch the grid follow. The letter F starts inside the unit square. When the F looks mirrored, the sheet has been flipped over.

![Your $A$ as a map of the plane. Put the blue tip on $(0, 1)$ and the orange tip on $(-1, 0)$: the sheet makes a quarter turn.](figure:drag_the_map)

## A mistake to watch for

The entries of $x$ multiply the **columns** of $A$. If you put them on the rows instead (written here as rows),

$$
{{ x_on_rows }} = ({{ rows_combined | join(", ") }})
$$

you get a different vector. The rows of a matrix also have a meaning, but a different one. Checkpoint 3 explains it.

## Next

Now the opposite direction. You get no matrix, only a map of the plane and the places where it sends two points.
