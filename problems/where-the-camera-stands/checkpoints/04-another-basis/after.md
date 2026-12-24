## Coordinates without solving

**In an orthonormal basis, every coordinate is a dot product with its basis vector.** To see why, take the dot product of $x = c_1 h_1 + c_2 h_2 + c_3 h_3 + c_4 h_4$ with $h_2$. Three terms vanish, because $h_2$ stands at a right angle to the other patterns, and $h_2 \cdot h_2 = 1$. What is left is $h_2 \cdot x = c_2$. For your patch:

$$
\begin{aligned} c_1 &= {{ k4.work[0] }} \\ c_2 &= {{ k4.work[1] }} \\ c_3 &= {{ k4.work[2] }} \\ c_4 &= {{ k4.work[3] }} \end{aligned}
$$

![Your patch as a sum of the four patterns, pixel by pixel.](figure:your_recipe)

It is the transpose once more. With the patterns as the columns of a matrix $H$, the sum is $x = Hc$, and the four dot products are $c = H^\top x$.

The slip is to leave out the factor $\tfrac12$. Patterns of $1$ and $-1$ still stand at right angles, but they have length 2, and every coordinate comes out twice too large.

## What a dropped coordinate costs

You kept $c_1 = {{ k4.kept[0] }}$ and $c_{{ k4.keep }} = {{ k4.kept[1] }}$, the two of largest size:

$$
{{ k4.built_combo }} = {{ k4.built | tex }}
$$

![The patch built from two coordinates, plus what was left out, gives your patch.](figure:kept_and_left_out)

What was left out is ${{ k4.rest_combo }}$. Compute its squared length from its four pixels, then from its two coordinates:

$$
\begin{aligned} & {{ k4.rest_work }} \\ & {{ k4.e2_work }} \end{aligned}
$$

It is the same number, and its root is the loss: ${{ k4.error_shown }}{% if not k4.error_whole %} \approx {{ k4.error_dec }}{% endif %}$. This is the theorem of Pythagoras: the patterns stand at right angles and have length 1, so the squares of the coordinates add up to the squared length.

So the coordinates themselves say what it costs to drop them, and dropping the smallest ones loses the least. That is how JPEG makes a photo small.

*Six Numbers, One Rotation* starts from vectors that are not orthonormal, and makes an orthonormal basis out of them.
