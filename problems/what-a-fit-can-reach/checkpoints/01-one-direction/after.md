## Your matrix, and what it leaves

Your pattern has $a^\top a = {{ k1.aa_work }} = {{ k1.aa }}$. The products $a_i\,a_j$ fill the matrix, and the division makes it a projection:

$$
P = \frac{1}{ {{ k1.aa }} }{{ k1.outer | tex }}{% if k1.reduces %} = {{ k1.P | tex }}{% endif %}
$$

For your patch, $a^\top b = {{ k1.ab_work }} = {{ k1.ab }}$, so the patch holds $g = {{ k1.g_work }}$ of the pattern:

$$
P\,b = {{ k1.along_name }} = {{ k1.along | tex }} \qquad b - P\,b = {{ k1.left | tex }}
$$

![Your patch (black) is the sum of two parts: the part along the pattern (green) and the leftover (purple).](figure:one_split)

Check the result. Take the dot product of the leftover and the pattern:

$$
a \cdot (b - P\,b) = {{ k1.check }} = 0
$$

Nothing of the pattern is left.

The same split can be drawn in space, with one axis for each pixel:

![Your patch $b$ as an arrow in space; the axes 1, 2 and 3 are the three pixels. Every amount of the pattern lies on the blue line. $P\,b$ (green) is the foot of the perpendicular from the tip of $b$, and the leftover (purple) meets the line at a right angle.](figure:one_space)

<!-- page -->

## What kind of matrix this is

Three things are true of your $P$. They will be true of every projection matrix in this problem.

- **It is symmetric.** The entry in row $i$ and column $j$ is $a_i\,a_j$ over ${{ k1.aa }}$, and $a_i\,a_j = a_j\,a_i$.
- **Twice is the same as once**: $P\,P = P$. The first $P$ puts the patch on the line of $a$. A patch on that line is already all pattern, so the second $P$ changes nothing.
- **It cannot be undone.** Look at the columns of your $P$: each one is a multiple of $a$. So the rank of $P$ is 1 and its determinant is 0. Many patches have the same $P\,b$, and no matrix can tell you which of them you started from. A projection forgets the part that it removes.

The matrix that removes the pattern is $I - P$:

$$
I - P = \frac{1}{ {{ k1.aa }} }{{ k1.remover | tex }}
$$

It is a projection as well: symmetric, and twice is the same as once. It projects onto all the patches that hold nothing of the pattern, a whole plane of them.

## Two slips to avoid

- **The division.** Without it, $a\,a^\top$ is not a projection: $(a\,a^\top)\,a = a\,(a^\top a) = {{ k1.aa }}\,a$, so your own pattern would come out ${{ k1.aa }}$ times too long. Dividing by the length of $a$ is not enough either. It has to be the length squared, $a^\top a$. Only a pattern of length 1 needs no division.
- **The constant pattern, copied.** Subtracting the mean removes the pattern $(1, 1, 1)$, and no other. The mean of your patch is ${{ k1.mean }}$, and your patch minus its mean is $({{ k1.mean_left | join(',\\ ') }})$. Dot that with your $a$: ${{ k1.mean_check }} = {{ k1.mean_dot }}$, not 0. Your pattern would still be in the patch.

## Next

One pattern spans a line. The next checkpoint removes two patterns at once. Two patterns span a plane, and the division by $a^\top a$ becomes something larger.
