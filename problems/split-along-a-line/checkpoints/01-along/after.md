## One number decides it

![Your $v$ split along $d$: the shadow $p$ (purple) on the line, and the rest $r$ (green), at a right angle to the line.{% if dim == 3 %} Space is not drawn here: $v$ and $d$ lie in one flat plane through the origin, and this is that plane, laid on the page.{% endif %}{% if short_split %} $p$ is short here: $v$ is nearly at a right angle to $d$.{% endif %}](figure:projected)

Look at $p$: it lies on the line, so it is some number $c$ times $d$. That number is all you have to find, and the right angle gives it. The rest $v - c\,d$ must have a dot product of 0 with $d$:

$$
(v - c\,d) \cdot d = 0 \quad\Longrightarrow\quad c = \frac{v \cdot d}{d \cdot d}, \qquad p = \frac{v \cdot d}{d \cdot d}\, d
$$

With your vectors, $v \cdot d = {{ vd }}$ and $d \cdot d = {{ dd }}$, so $c = {{ c_tex }}$ and

$$
p = {{ c_tex }} {{ d | tex }} = {{ proj | tex }}
$$

## $d \cdot d$, not $\lVert d \rVert$

The bottom of the fraction is $d \cdot d = \lVert d \rVert^2$. A common slip is to divide by $\lVert d \rVert$ only. To see why both are needed, write $u = d / \lVert d \rVert$, the arrow of length 1 along $d$. Then

$$
p = (v \cdot u)\, u
$$

- The number $v \cdot u = \frac{v \cdot d}{\lVert d \rVert}$ is how long the shadow is. It is negative when the angle between $v$ and $d$ is more than $90^\circ$. It is called the **scalar component** of $v$ along $d$; yours is ${{ comp_tex }}$.
- The second $u$ makes an arrow of that length, along the line.

Each $u$ brings one $\lVert d \rVert$ to the bottom. With a direction of length 1, the fraction disappears. That is why vision code keeps its normals and directions at length 1.

## Only the line matters

Put $2d$ or $-d$ in place of $d$. The top and the bottom of the fraction change by the same factor, so $p$ stays where it is. The shadow depends on the line, not on the arrow you chose on it.

Try it below. The widget starts with {% if dim == 2 %}your $d$ and $v${% else %}two vectors of a plane, since yours are in space{% endif %}. Drag the tip of $d$ along its line, even past the origin: the purple shadow does not move. Now turn $d$ off the line: the shadow moves. The number under the widget is the scalar component, the length of the shadow with its sign.

![$d$ (blue) and $v$ (orange) to drag, and the shadow of $v$ on $d$ (purple).](figure:drag_widget)

## Not the other way round

![With numbers of its own, $v = (1, 4)$ and $d = (4, 1)$: the shadow of $v$ on $d$ (purple), and the shadow of $d$ on $v$ (red). Two different arrows, on two different lines.](figure:swapped)

The two vectors do not play the same part. Look at the red arrow: it is the shadow of $d$ on $v$. It lies on the line along $v$, so it cannot be $p$.

## In vision

The scalar component is already a vision formula. Take a matte surface with the unit normal $n$, lit from the unit direction $l$. Its brightness is proportional to $n \cdot l$ (Lambert's law): the length of the shadow of $l$ on the normal.

## Next

$p$ is the part of $v$ along the line. Next comes the part away from it.
