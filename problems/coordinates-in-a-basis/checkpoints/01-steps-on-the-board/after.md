## An address is the solution of a system

From the board to the image, you walk:

$$
{{ o | tex }} {{ k1.walk }} = {{ k1.pixel | tex }}
$$

From the image to the board, you solve $Bc = q - o$. The way from the origin to your pixel is $q - o = ({{ k1.d | join(', ') }})$, and its $x$ and $y$ entries give one equation each:

$$
{{ k1.eq_x }} \qquad {{ k1.eq_y }} \quad\Longrightarrow\quad c = {{ k1.c | tex }}
$$

![The walk to $q$ on the grid of your board: first along $b_1$, then along $b_2$.{% if board == 'corner' %} A short arrow is a part of a step.{% endif %}](figure:your_address)

## Why not a dot product?

It is tempting to read the coordinates one at a time, with the dot products of $q - o$ and the two steps: ${{ k1.dots[0] }}$ and ${{ k1.dots[1] }}$. They are not your $c$. Dividing by the squared lengths, as a [projection](concept:vector-projection) does, does not help:

$$
s_1 = \frac{b_1 \cdot (q - o)}{b_1 \cdot b_1} = {{ k1.s[0] }} \qquad s_2 = \frac{b_2 \cdot (q - o)}{b_2 \cdot b_2} = {{ k1.s[1] }}
$$

![The line of $b_1$ through $o$, with a dot at every whole step. The grid slides $q$ along $b_2$ to this line and reads $c_1$ (green). The projection drops $q$ at a right angle and reads $s_1$ (red).](figure:slide_or_drop)

The grid slides $q$ to the line **along $b_2$**. The projection drops it **at a right angle**. The numbers say the same: put ${q - o = c_1\,b_1 + c_2\,b_2}$ into the dot product with $b_1$.

$$
b_1 \cdot (q - o) = c_1\,(b_1 \cdot b_1) + c_2\,(b_1 \cdot b_2)
$$

The second part spoils the shortcut: your $b_1 \cdot b_2$ is ${{ k1.b12 }}$. Only when the two steps are at a right angle is that part 0, and then $s_1$ and $s_2$ are the coordinates. On any other grid you solve the system.

## Next

Two steps that do not lie on one line give every pixel exactly one address. What happens when somebody gives you a third step?
