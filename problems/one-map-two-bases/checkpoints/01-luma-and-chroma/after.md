{%- set sh = colour.show -%}
## The inverse leads into the basis

The columns of $P$ are the new basis vectors, written in RGB. So $P$ takes coordinates and gives RGB numbers: $x = Pc$. You needed the other direction, and that is the inverse:

$$
T = P^{-1} = {{ sh.T | tex }} \qquad c = P^{-1} x = {{ sh.c | tex }}
$$

$P^{-1}$ has to be worked out, here by a whole elimination, before you can change any coordinates. The way back is easy. The coordinates are a recipe, and $P$ follows it:

$$
x = {{ sh.recipe }}
$$

![Your pixel, built from its coordinates. The first part is grey: three equal bars. The two chroma parts move the channels away from that grey, some up and some down.](figure:recipe)

## Which matrix goes which way

$P$ is "the matrix of the new basis", so it is easy to think that it leads into that basis. It leads out of it:

$$
\text{coordinates} \ \xrightarrow{\ P\ }\ \text{RGB} \qquad\qquad \text{RGB} \ \xrightarrow{\ P^{-1}\ }\ \text{coordinates}
$$

If you put your RGB numbers into $P$, you get $Px = ({{ sh.Px | join(", ") }})$. Those are the RGB numbers that belong to the coordinates $({{ colour.x | join(", ") }})$, not the coordinates of your pixel.

## Next

You can now go into luma and chroma, and back. In between, you can do something to the pixel.
