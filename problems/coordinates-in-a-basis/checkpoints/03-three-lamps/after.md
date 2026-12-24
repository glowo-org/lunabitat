## The same coordinates, for the lamp and for its photo

{% if light == 'forward' %}With your three lamps as the columns of a matrix, the coordinates of $l$ are the solution of a system:

$$
{{ k3.L | tex }} \begin{bmatrix} c_1 \\ c_2 \\ c_3 \end{bmatrix} = {{ target | tex }} \quad\Longrightarrow\quad c = {{ k3.c | tex }}
$$

The photo under $l$ has the same coordinates in the basis of the three photos. Its top left pixel is ${{ k3.first_pixel }} = {{ k3.photo[0][0] }}$, and the whole photo is

$$
{{ k3.combo_photos }} = {{ k3.photo | tex }}
$$
{% else %}Every pixel gives one equation. The top left, the top right and the bottom left pixel are enough:

$$
\begin{aligned} {{ k3.eqs[0] }} \\ {{ k3.eqs[1] }} \\ {{ k3.eqs[2] }} \end{aligned} \quad\Longrightarrow\quad c = {{ k3.c | tex }}
$$

The bottom right pixel is the check: ${{ k3.fourth }} = {{ shot[1][1] }}$, as it must be. The lamp has the same coordinates in the basis of the three lamps:

$$
l = {{ k3.combo_lamps }} = {{ k3.lamp | tex }}
$$
{% endif %}
![The three photos with their coefficients, and the photo under the lamp $l$.](figure:relit)

{% if light == 'forward' %}The slip is to take the entries of $l$ for the coefficients. They are its coordinates in the standard basis, and your photos were not taken under lamps along the three axes. The mix ${{ k3.standard_combo }}$ is not the photo: it has ${{ k3.standard[0] | join(', ') }}$ in the top row and ${{ k3.standard[1] | join(', ') }}$ in the bottom row.{% else %}The slip is to give $c$ as the lamp. The entries $({{ k3.lamp | join(', ') }})$ of $l$ are its coordinates in the standard basis, and $c$ are its coordinates in the basis of your three lamps.{% endif %}

## Three photos are enough

A photo with four pixels is a vector with four entries, and such vectors fill a space of dimension 4. But every lamp is a combination of your three, so every photo of your object is a combination of your three photos. The photos it can show fill only a part of that space, of dimension 3, and $P_1$, $P_2$, $P_3$ are a basis of that part.

A real photo has millions of pixels, and for a matte object without shadows the count is still 3. That is why relighting needs three photos, and not the shape of the object.

On a board or among photos, a basis is a set of independent vectors that reach everything, and the coordinates of a vector are its one recipe. *Same Map, Other Axes* asks next what a map looks like in a basis of your own.
