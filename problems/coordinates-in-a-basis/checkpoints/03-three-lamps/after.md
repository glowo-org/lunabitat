## The coordinates

{% if light == 'forward' %}The lamps are the columns of $L$, and the system is

$$
{{ k3.L | tex }} \begin{bmatrix} c_1 \\ c_2 \\ c_3 \end{bmatrix} = {{ target | tex }}
$$

Elimination gives

$$
c = {{ k3.c | tex }}
$$

Check it by walking:

$$
{{ k3.combo_lamps }} = {{ k3.lamp | tex }}
$$
{% else %}The top left pixel, the top right pixel and the bottom left pixel give the three equations

$$
\begin{aligned} {{ k3.eqs[0] }} \\ {{ k3.eqs[1] }} \\ {{ k3.eqs[2] }} \end{aligned}
$$

Elimination gives

$$
c = {{ k3.c | tex }}
$$

The bottom right pixel is the check: ${{ k3.fourth }} = {{ shot[1][1] }}$, as it must be.
{% endif %}
## {{ 'The photo' if light == 'forward' else 'The lamp' }}

{% if light == 'forward' %}The photo under $l$ is the same combination of the three photos, pixel by pixel. The top left pixel is ${{ k3.first_pixel }} = {{ k3.photo[0][0] }}$, and the whole photo is

$$
{{ k3.combo_photos }} = {{ k3.photo | tex }}
$$
{% else %}The lamp is the same combination of the three lamps:

$$
l = {{ k3.combo_lamps }} = {{ k3.lamp | tex }}
$$

![Your three lamps, and the lamp $l$ that gave the fourth photo.](figure:found_lamp)

The photos show the same combination:
{% endif %}
![The three photos with their coefficients, and the photo under the lamp $l$.](figure:relit)

Look at the signs of your coordinates. No lamp has negative strength, so nobody could have set up this light by turning your three lamps up and down. With the photos it is no problem: you subtract.

## What you never needed

Every pixel has its hidden vector $m$, and here are yours, in the order top left, top right, bottom left, bottom right:

$$
{{ k3.scene }}
$$

Check one pixel: for the top left one, $m \cdot l = {{ k3.check }}$. That is the top left pixel of the photo under $l$.

You did not have these vectors, and you did not need them. The three photos already hold everything the camera can ever see of this object: its photo under any lamp is a combination of them. Here is what that means in numbers. A photo with four pixels is a vector with four entries, and such vectors fill a space of dimension 4. The photos of your object fill only a part of it, a part of dimension 3: the three photos are a basis of that part, and $c$ are the coordinates in it. A real photo has millions of pixels, and for a matte object without shadows the count is still 3.

Here is the same fact, seen from the other side. For each pixel, your three photos give three numbers, and those are $m \cdot l_1$, $m \cdot l_2$ and $m \cdot l_3$. That is a system of three equations for $m$. Solving it for every pixel gives the tilt of every patch, and from the tilts the shape of the object. The method is called *photometric stereo*.

## Two shortcuts that fail

- **Dot products.** The numbers ${{ k3.dot_names }}$ are $({{ k3.dots | join(', ') }})$, not your $c$. Your {{ 'lamps' if light == 'forward' else 'photos' }} are not at right angles to each other. It is the same trap as on the board.
- **The entries of the lamp taken for coefficients.** {% if light == 'forward' %}With the entries of $l$ as coefficients, you get ${{ k3.standard_combo }}$. Its pixels are ${{ k3.standard[0] | join(', ') }}$ in the top row and ${{ k3.standard[1] | join(', ') }}$ in the bottom row: another photo.{% else %}Your $c$ is not the lamp: the lamp is $({{ k3.lamp | join(', ') }})$.{% endif %} The entries $x$, $y$, $z$ of a lamp are its coordinates in the standard basis $e_1$, $e_2$, $e_3$. They would be the right coefficients if the three photos had been taken with lamps along the three axes. Yours were taken with $l_1$, $l_2$ and $l_3$, so the coefficients are the coordinates in that basis.

## What to practise next

You have used the three words of this problem in the plane, in space, and among photos: a **basis** is a set of independent vectors that reach everything, the **coordinates** of a vector are the numbers of its one recipe, and the **dimension** is how many vectors a basis needs.

One vector had other coordinates in each basis. The next problem of this block, *Same Map, Other Axes*, changes from one basis to another with a matrix, and asks what a map looks like in a basis of your own. After it, the block goes on to the bases in which dot products do give the coordinates.

If the elimination of this checkpoint was slow, *Three Matches, One Affine Map* trains it. If the line of recipes of checkpoint 2 was new to you, go back to *None, One or a Line of Them*.
