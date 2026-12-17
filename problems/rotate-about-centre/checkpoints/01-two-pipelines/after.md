## The step that acts first stands on the right

{% set one = two.show.pipe1 %}{% set other = two.show.pipe2 -%}
Follow a point $x$ through pipeline 1. The {{ one.first_word }} comes first, so $x$ becomes ${{ one.first_name }}x$. Then the {{ one.last_word }} acts on that: ${{ one.last_name }}({{ one.first_name }}x)$. The rule $(AB)x = A(Bx)$ says this is $({{ one.last_name }}{{ one.first_name }})x$:

$$
M_1 = {{ one.product }} = {{ one.left | tex }} {{ one.right | tex }} = {{ one.M | tex }}
$$

![Pipeline 1, step by step, on the unit square and the letter F (dashed: before the step). At the end, the blue and orange arrows are the columns of $M_1$.](figure:pipeline_1)

Pipeline 2 does the {{ other.first_word }} first, so its matrix is the other product:

$$
M_2 = {{ other.product }} = {{ other.left | tex }} {{ other.right | tex }} = {{ other.M | tex }}
$$

![Pipeline 2, in the same frame.](figure:pipeline_2)

So a product names its steps from right to left: the last step on the left, the first step on the right. The reason is simple. The vector stands on the right, so the matrix next to it is the one that reaches it first.

## Your keypoint

Pipeline 1 takes $K = ({{ two.K | join(", ") }})$ to ${{ one.first_name }}K = ({{ one.step | join(", ") }})$, and the {{ one.last_word }} takes that to $({{ one.end | join(", ") }})$. Pipeline 2 takes $K$ to ${{ other.first_name }}K = ({{ other.step | join(", ") }})$, and the {{ other.last_word }} takes that to $({{ other.end | join(", ") }})$. Same point, same two steps, two different places.

![$K$ (hollow) through pipeline 1 (solid arrows) and pipeline 2 (dashed arrows).](figure:keypoint)

## What the two orders do to a square

Look at the last pictures of the two pipelines. The unit square has the sides $e_1$ and $e_2$, and the columns of a matrix are where those two sides end up.

**Stretch first** (pipeline {{ two.show.stretch_first }}). The square becomes a rectangle {{ two.a }} wide and {{ two.b }} high, and the rotation turns that rectangle without changing its shape. The columns of $R\,S$ are $({{ two.show.RS_columns[0] | join(", ") }})$ and $({{ two.show.RS_columns[1] | join(", ") }})$. Their dot product is 0: the corner is still a right angle, and the sides still measure {{ two.a }} and {{ two.b }}.

{% if two.kind == "quarter" -%}
**Rotation first** (pipeline {{ two.show.rotation_first }}). The square is turned, then the stretch pulls along the $x$ and $y$ axes. After a quarter turn, the sides of the square lie along those axes again, so the result is a rectangle once more. But the sides have swapped roles: the side that began as $e_1$ now stands upright, where the stretch multiplies by {{ two.b }}, not by {{ two.a }}. The columns of $S\,R$ are $({{ two.show.SR_columns[0] | join(", ") }})$ and $({{ two.show.SR_columns[1] | join(", ") }})$: a rectangle {{ two.a }} wide and {{ two.b }} high. Pipeline {{ two.show.stretch_first }} ends with one that is {{ two.b }} wide and {{ two.a }} high.

A quarter turn is the easy case. With a turn that is not a multiple of a quarter turn, the stretch would meet a tilted square and pull it out of shape: "rotation first" would give a parallelogram with no right angle left.
{%- else -%}
**Rotation first** (pipeline {{ two.show.rotation_first }}). The square is turned, then the stretch pulls along the $x$ and $y$ axes, which are no longer the directions of its sides. The columns of $S\,R$ are $({{ two.show.SR_columns[0] | join(", ") }})$ and $({{ two.show.SR_columns[1] | join(", ") }})$, and their dot product is ${{ two.show.SR_dot }}$, not 0. The right angle is gone: the tilted square has become a parallelogram, a shape that no turn of a rectangle can give.
{%- endif %}

So the two orders do not lead to the same result. "Stretch, then turn" turns a stretched picture. "Turn, then stretch" stretches a turned picture, along axes that the picture no longer shares.

## When the order does not matter

A few pairs of matrices can be swapped. They are the exceptions, so it helps to know them.

- A **uniform** scale multiplies $x$ and $y$ by the same number $k$. Its matrix is $k$ times the identity, and $(kI)A = kA = A(kI)$ for every matrix $A$. So a zoom and a rotation can come in either order.
- Two rotations of the plane about the origin: a turn by $\alpha$ and a turn by $\beta$ make a turn by $\alpha + \beta$ either way.
- Two stretches along the same axes.

Your $S$ is none of these next to $R$, because it stretches $x$ and $y$ by different amounts. When a pipeline has a non-uniform stretch, a shear or a mirror next to a rotation, multiply its matrices in the order in which the steps run, with the first step on the right.

## Next

Every map so far has kept the origin in place, since a matrix times the zero vector is the zero vector. That is a real limit. The origin of an image is a corner, and you want to turn a photo about its centre.
