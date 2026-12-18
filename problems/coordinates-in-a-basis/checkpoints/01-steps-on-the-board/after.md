## The pixel of the board point

Start at the origin. The first coordinate, ${{ at[0] }}$, counts steps along $b_1$, and the second, ${{ at[1] }}$, counts steps along $b_2$. A negative number is a walk backwards.

$$
{{ o | tex }} {{ k1.walk }} = {{ k1.pixel | tex }}
$$

![The grid of your board, continued across the image, and the walk from $o$ to the board point $({{ at | join(', ') }})$.{% if board == 'centre' %} A short arrow is half a step.{% endif %}](figure:your_walk)

## The coordinates of the pixel

The way from the origin to the pixel is $q - o = ({{ k1.d | join(', ') }})$. Its $x$ entries and its $y$ entries give the two equations

$$
{{ k1.eq_x }} \qquad {{ k1.eq_y }}
$$

and their solution is

$$
c = {{ k1.c | tex }}
$$

![The walk to $q$ on the grid of your board: first along $b_1$, then along $b_2$.{% if board == 'corner' %} A short arrow is a part of a step.{% endif %}](figure:your_address)

{% if board == 'corner' %}Your pixel lies between the corners of the board, so at least one of its coordinates is a fraction. That is normal: a point on the board does not have to be a corner. A mark inside a square, or a pixel you click, has fractional board coordinates.{% else %}Your pixel is a corner of the board: both coordinates are whole numbers. A detector uses exactly this to tell which corner it has found.{% endif %}

## Why not a dot product?

You know a tool that measures how far a vector reaches along a direction: the dot product, and with it the projection of *Along the Line and Away from It*. It is tempting to read the coordinates with it, one at a time:

$$
s_1 = \frac{b_1 \cdot (q - o)}{b_1 \cdot b_1} \qquad s_2 = \frac{b_2 \cdot (q - o)}{b_2 \cdot b_2}
$$

For your numbers that gives $s = ({{ k1.s | join(', ') }})$, and the coordinates are $c = ({{ k1.c | join(', ') }})$. Without the division it is further off: the two dot products are ${{ k1.dots[0] }}$ and ${{ k1.dots[1] }}$.

![The line of $b_1$ through $o$, with a dot at every whole step. The grid reads $c_1$ by sliding $q$ along the direction of $b_2$ until it meets that line (green). The projection drops $q$ onto the line at a right angle (red), and lands at $s_1$.](figure:slide_or_drop)

Look at the two dashed lines. The grid of the board reads $c_1$ by sliding **along $b_2$**. The projection goes to the line by the shortest way, **at a right angle**. The two meet the line in the same place only when $b_2$ is itself at a right angle to $b_1$.

The numbers say the same. Put the walk $q - o = c_1\,b_1 + c_2\,b_2$ into the dot product with $b_1$:

$$
b_1 \cdot (q - o) = c_1\,(b_1 \cdot b_1) + c_2\,(b_1 \cdot b_2)
$$

With your numbers this reads ${{ k1.dots[0] }} = {{ k1.split }}$. The first part is the one you want. The second part is there because your $b_2$ also points a little along $b_1$: $b_1 \cdot b_2 = {{ k1.b12 }}$, not 0.

So keep these two cases apart.

- The vectors of the basis are at right angles to each other: then the projection formula gives the coordinates, one at a time. If the vectors also have length 1, the dot product alone gives them. The standard basis is like that, and this is why $x$ and $y$ are so easy to read. Such a basis is called **orthonormal**, and later problems of this block are about them.
- Any other basis: solve $Bc = q - o$.

## Try it

Below is your board again, with its origin at the centre of the picture and $y$ down. The blue arrow is $b_1$ and the orange arrow is $b_2$; the matrix under the picture is $B$. {% if k1.carried == 'q' %}The green point is your pixel $q$, with the board coordinates $({{ k1.c | join(', ') }})$.{% else %}The green point $a$ has the board coordinates $({{ k1.carried_c | join(', ') }})$. (Your $q$ is too far out for this view, but it behaves in the same way.){% endif %}

Drag the tips of the arrows. This is what a moving camera does to the board in the image. The grid changes and the point moves with it, but its board coordinates stay the same.

![Your board with its origin at the centre. Put the blue tip on $(1, 0)$ and the orange tip on $(0, 1)$: one step of the board is now one pixel, and board coordinates are the same as $x$ and $y$. Then put the orange tip on the line of the blue arrow: the grid falls onto that line, and the two arrows are no longer a basis.](figure:drag_the_board)

## Next

Two steps that do not lie on one line give every pixel exactly one address. What happens when somebody gives you a third step?
