## Dot products, and nothing else

Each coordinate is the dot product of your patch with one pattern. The pattern gives the signs, and its $\tfrac12$ stands in front:

$$
\begin{aligned} c_1 &= {{ k4.work[0] }} \\ c_2 &= {{ k4.work[1] }} \\ c_3 &= {{ k4.work[2] }} \\ c_4 &= {{ k4.work[3] }} \end{aligned}
$$

![Your patch as its recipe. Add the four squares pixel by pixel and you get the patch.](figure:your_recipe)

You solved no system of equations. With the patterns in the columns of a matrix $H$ of four rows and four columns, the recipe is $x = Hc$, and the four dot products are $c = H^\top x$. So $H^\top$ undoes $H$: it is checkpoint 1 again, $H^\top H = I$, with four columns where a rotation of space has three.

The factor $\tfrac12$ matters. Patterns of $+1$ and $-1$ still stand at right angles, but they have length 2, and the dot products with them come out as $({{ k4.raw | join(", ") }})$: twice too large. A basis whose vectors stand at right angles but do not have length 1 is called orthogonal, and it needs a division by the squared length for each coordinate. Only an orthonormal basis gives the coordinates as plain dot products.

## Two coordinates

The largest in size are $c_1 = {{ k4.kept[0] }}$ and $c_{{ k4.keep }} = {{ k4.kept[1] }}${% if k4.kept[1] < 0 %}, and $c_{{ k4.keep }}$ is kept even though it is negative{% endif %}. So the patch is built from the flat pattern and the {{ k4.kept_name }} pattern:

$$
{{ k4.built_combo }} = {{ k4.built | tex }}
$$

Its top left pixel, for example, is ${{ k4.first_pixel }}$.

Look at what this patch is. In it, {{ k4.means }}: {{ k4.lost }}.

![The patch built from two coordinates, plus what was left out, gives your patch.](figure:kept_and_left_out)

## What is lost

What was left out is the rest of the recipe:

$$
{{ k4.rest_combo }} = {{ k4.rest | tex }}
$$

From its pixels, its squared length is ${{ k4.rest_work }}$. From the two coordinates that you set to zero, ${{ k4.e2_work }}$. It is the same number, and so the length is

$$
{{ k4.error_shown }}{% if not k4.error_whole %} \approx {{ k4.error_dec }}{% endif %}
$$

This is no accident. For a combination of orthonormal vectors, the squared length is the sum of the squares of the coefficients: all the mixed products vanish, because the vectors stand at right angles, and each square counts once, because they have length 1. It is the theorem of Pythagoras with more than two sides. Note that the squares add, and not the sizes: ${{ k4.added }}$ would be too much.

So you never have to build a patch to know how much a dropped coordinate costs. The coordinates themselves say it. That is why "drop the smallest ones" is the right rule: it loses the least length for the number of coordinates that you keep.

<!-- page -->

## Lengths are kept

The same holds for the whole patch. From the pixels, the squared length of your patch is

$$
{{ k4.energy_x }}
$$

and from the coordinates it is

$$
{{ k4.energy_c }}
$$

Changing to the basis of the patterns is a product with the orthogonal matrix $H^\top$, and an orthogonal matrix keeps lengths. In checkpoint 2 the direction $d$ kept its length when the pose turned it, and here a patch keeps its length when you write it in patterns. Of that squared length, the two coordinates you kept hold ${{ k4.kept_energy }}$, which is about {{ k4.share }} per cent.

## JPEG, at full size

JPEG cuts an image into blocks of eight by eight pixels. Each block is a vector with 64 entries, and JPEG writes it in a basis of 64 patterns made of cosines: a flat one, slow waves, fast waves. That change of basis is the **discrete cosine transform**. Its patterns are orthonormal, so the coordinates are 64 dot products, and the block comes back with the transpose.

In a photo, most blocks are smooth: a few coordinates of slow patterns are large, and the many coordinates of fast patterns are close to zero. JPEG stores the small ones coarsely or not at all. What that costs is what you computed here: the squares of what was dropped.

## One matrix, four uses

An orthogonal matrix passes the test $Q^\top Q = I$, and everything in this problem came from that line:

- its columns are an orthonormal basis, and its transpose is its inverse;
- so a pose is turned round without solving anything, and a camera stands at $-R^\top t$;
- a product of rotations is a rotation, which leads from one camera to another;
- and coordinates in an orthonormal basis are dot products, with lengths that stay the same.

## What to practise next

The bases of this problem were handed to you ready. The next problem of this block, *Six Numbers, One Rotation*, starts from vectors that are not orthonormal and makes an orthonormal basis out of them. That is also how a drifted rotation, like the one of checkpoint 1, is repaired.

If the cross product of checkpoint 1 was slow, *Normals, Areas and Lines Through Points* trains it. If the order of the matrices in checkpoint 3 was hard to decide, go back to *Order of Composition*. And *Same Map, Other Axes* has the change of basis with a general matrix $P$, where the inverse has to be worked out.
