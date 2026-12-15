## The step that acts first stands on the right

{% set one = two.show.pipe1 %}{% set other = two.show.pipe2 -%}
Pipeline 1 does the {{ one.first_word }} first. A point $x$ becomes ${{ one.first_name }}x$, then ${{ one.last_name }}({{ one.first_name }}x)$, and the rule $(AB)x = A(Bx)$ says that this is $({{ one.last_name }}{{ one.first_name }})x$:

$$
M_1 = {{ one.product }} = {{ one.left | tex }} {{ one.right | tex }} = {{ one.M | tex }}
$$

Pipeline 2 does the {{ other.first_word }} first, so its matrix is the other product:

$$
M_2 = {{ other.product }} = {{ other.left | tex }} {{ other.right | tex }} = {{ other.M | tex }}
$$

Read from left to right, a product names its steps from the last to the first. There is nothing deep behind it, only the place where the vector stands: on the right. The matrix next to the vector is the one that reaches it first.

Your keypoint says the same. Pipeline 1 takes $K = ({{ two.K | join(", ") }})$ to ${{ one.first_name }}K = ({{ one.step | join(", ") }})$, and the {{ one.last_word }} takes that to $({{ one.end | join(", ") }})$. Pipeline 2 takes $K$ to ${{ other.first_name }}K = ({{ other.step | join(", ") }})$, and the {{ other.last_word }} takes that to $({{ other.end | join(", ") }})$. Same point, same two steps, two different places.

## What the two orders do to a square

Follow the unit square, whose sides are $e_1$ and $e_2$. The columns of a matrix are where those two sides end up.

**Stretch first** (pipeline {{ two.show.stretch_first }}). The square becomes a rectangle {{ two.a }} wide and {{ two.b }} high, and the rotation turns that rectangle as it is. The columns of $R\,S$ are $({{ two.show.RS_columns[0] | join(", ") }})$ and $({{ two.show.RS_columns[1] | join(", ") }})$. Their dot product is 0: the corner is still a right angle, and the sides still measure {{ two.a }} and {{ two.b }}.

{% if two.kind == "quarter" -%}
**Rotation first** (pipeline {{ two.show.rotation_first }}). The square is turned, and then the stretch pulls along the $x$ and $y$ axes. After a quarter turn the sides of the square lie along those axes again, so the result is once more a rectangle. But the sides have changed roles: the side that began as $e_1$ now stands upright, where the stretch multiplies by {{ two.b }} and not by {{ two.a }}. The columns of $S\,R$ are $({{ two.show.SR_columns[0] | join(", ") }})$ and $({{ two.show.SR_columns[1] | join(", ") }})$: a rectangle {{ two.a }} wide and {{ two.b }} high, where pipeline {{ two.show.stretch_first }} ends with one that is {{ two.b }} wide and {{ two.a }} high.

A quarter turn is the mildest case there is. With any rotation that is not a multiple of a quarter turn, the stretch would meet a tilted square and pull it out of shape: the result of "rotation first" would be a parallelogram with no right angle left in it.
{%- else -%}
**Rotation first** (pipeline {{ two.show.rotation_first }}). The square is turned, and then the stretch pulls along the $x$ and $y$ axes, which are no longer the directions of its sides. The columns of $S\,R$ are $({{ two.show.SR_columns[0] | join(", ") }})$ and $({{ two.show.SR_columns[1] | join(", ") }})$, and their dot product is ${{ two.show.SR_dot }}$, not 0. The right angle is gone: the tilted square has been pulled into a parallelogram, a shape that no rotation of a rectangle can give.
{%- endif %}

So the two orders are not two routes to one result. "Stretch, then turn" turns a stretched picture. "Turn, then stretch" stretches a turned picture, along axes that the picture no longer shares.

## When the order does not matter

Some pairs of matrices can be swapped, and it helps to know them, because they are the exceptions.

- A **uniform** scale, which multiplies $x$ and $y$ by the same number $k$, is $k$ times the identity matrix, and $(kI)A = kA = A(kI)$ for every matrix $A$. A zoom and a rotation can come in either order.
- Two rotations of the plane about the origin: a turn by $\alpha$ and a turn by $\beta$ make a turn by $\alpha + \beta$ either way.
- Two stretches along the same axes.

Your $S$ is none of these next to $R$, because it stretches $x$ and $y$ by different amounts. As soon as a pipeline holds a non-uniform stretch, a shear or a mirror next to a rotation, its matrices must be multiplied in the order in which the steps run, the first step on the right.

## Next

Every map so far has left the origin where it was, since a matrix times the zero vector is the zero vector. That is a real limit. The origin of an image is a corner, and a photo is meant to turn about its centre.
