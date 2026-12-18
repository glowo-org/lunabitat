## Your three moves

![Left: your $a_2$ split by move 2. The purple bar on the line of $a_1$ is its part along $q_1$, and the green arrow $u_2$ is what is left, at a right angle to the line. When $a_1$ is long, it runs on past the edge of this picture. Right: the same plane, much larger, with the circle of radius 1. $q_1$ lies on the line of $a_1$ (light blue), and $q_2$ points the way $u_2$ points.](figure:plane_steps)

**Move 1.** The length of $a_1$ is $\sqrt{ {{ k1.sq1 }} } = \sqrt{ {{ k1.n1 }} } = {{ k1.t11 }}$, so

$$
q_1 = {{ k1.q1 | tex }}
$$

**Move 2.** The dot product is $q_1 \cdot a_2 = {{ k1.dots }} = {{ k1.t12 }}$. So the part of $a_2$ along $q_1$ is ${{ k1.part_name }}$, and

$$
u_2 = a_2 {{ k1.less }} = {{ k1.u2 | tex }}
$$

**Move 3.** The length of $u_2$ is $\sqrt{ {{ k1.sq2 }} } = \sqrt{ {{ k1.n2 }} } = {{ k1.t22 }}$, so

$$
q_2 = {{ k1.q2 | tex }}
$$

The check: $q_1 \cdot q_2 = {{ k1.check }} = 0$.

## Why move 2 needs no division

In *Along the Line and Away from It* the part of $v$ along a direction $d$ was

$$
\frac{v \cdot d}{d \cdot d}\, d
$$

Here the direction is $q_1$, and $q_1 \cdot q_1 = 1$. The bottom of the fraction is 1, and it disappears. That is why move 1 comes first: once $q_1$ has length 1, a dot product with it is already the number you need.

The common slip is to use $a_1$ in move 2 and still not divide. With your numbers that takes away $(a_1 \cdot a_2)\,a_1 = {{ k1.a1a2 }}\,a_1 = {{ k1.too_much }}$. This is ${{ k1.n1 }}$ times too much, and what is left, ${{ k1.bad_rest }}$, is not at a right angle to $a_1$.

## Which side $q_2$ takes

Look at the circle in the right picture. Only two arrows of length 1 stand at a right angle to $q_1$: $q_1$ turned a quarter turn to the left, which is ${{ k1.turned }}$, and the opposite arrow.

Gram–Schmidt takes the one on the side of $a_2$. Move 2 only takes something along the line of $a_1$ away from $a_2$, so $u_2$ stays on the side of that line where $a_2$ is. {% if k1.left %}Your $a_2$ lies to the left of $a_1$, so your $q_2$ is $q_1$ turned to the left.{% else %}Your $a_2$ lies to the right of $a_1$, so your $q_2$ is $q_1$ turned to the right: the opposite of ${{ k1.turned }}$.{% endif %}

Try it below. {% if k1.shorter %}The widget starts with your $a_2$, and with ${{ k1.along }}$ in place of $a_1$: it points the way $a_1$ points and is shorter, so $q_1$ and the part of $a_2$ along it stay the same.{% else %}The widget starts with your $a_1$ and $a_2$.{% endif %} The purple arrow is the part of $a_2$ along $a_1$, and the dashed line from its tip to the tip of $a_2$ is $u_2$. The purple words under the widget, "shadow of a₂ on a₁", give the number $q_1 \cdot a_2$.

- Move the tip of $a_2$ to ${{ k1.target }}$. That is one step in the direction of $a_1$ or against it, so the tip stays on a line parallel to $a_1$. The purple arrow grows or shrinks, and the dashed line keeps its length and its direction: $q_2$ does not change.
- Drag the tip of $a_2$ across the line of $a_1$. The dashed line changes sides, and $q_2$ with it.
- Put the tip of $a_2$ on the line of $a_1$. Nothing is left, and there is no $q_2$. Gram–Schmidt needs two arrows that do not lie on one line.

![$a_1$ (blue) and $a_2$ (orange) to drag, and the part of $a_2$ along $a_1$ (purple).](figure:drag_plane)

## The first arrow is trusted

![Your two arrows run out of the circle as thin lines. Left: $a_1$ goes first, as you did it, and the frame is your $q_1$, $q_2$. Right: $a_2$ goes first: it keeps its direction (orange), and $a_1$ is the one that is bent (blue). The two frames are not the same.](figure:other_order)

The recipe does not treat the two arrows alike. The first one keeps its direction, and the second one is bent. Start with $a_2$, and you get another frame: look at the right picture.

So the order is a choice. Put first the arrow that you trust more.

## Next

The same three moves work in space. Next you run them on the six numbers of a pose network.
