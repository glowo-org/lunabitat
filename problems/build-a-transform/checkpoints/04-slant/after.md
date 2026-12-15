## One arrow stays, one slides

![Your shear on the unit square (dashed): $Se_1$ and $Se_2$ are where $e_1$ and $e_2$ land. The gray arrow is the slide, by $k$.](figure:basis_slides)

{% if slant.axis == "x" -%}
Look at the two arrows. $e_1$ lies on the $x$ axis, which the shear leaves alone, so it stays at $(1, 0)$. $e_2 = (0, 1)$ has $y = 1$, so it slides by $k$ and lands on $(k, 1)$. Whatever the factor is, a shear along $x$ has the matrix

$$
\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}
$$
{%- else -%}
Look at the two arrows. $e_2$ lies on the $y$ axis, which the shear leaves alone, so it stays at $(0, 1)$. $e_1 = (1, 0)$ has $x = 1$, so it slides by $k$ and lands on $(1, k)$. Whatever the factor is, a shear along $y$ has the matrix

$$
\begin{bmatrix} 1 & 0 \\ k & 1 \end{bmatrix}
$$
{%- endif %}

## The factor

{% if slant.axis == "x" -%}
The end of the stroke, $T = ({{ slant.tip | join(", ") }})$, has $y = {{ slant.tip[1] }}$, so it slides by $k$ times ${{ slant.show.across }}$. To reach the $y$ axis it has to slide by ${{ slant.show.need }}$:
{%- else -%}
The end of the baseline, $T = ({{ slant.tip | join(", ") }})$, has $x = {{ slant.tip[0] }}$, so it slides by $k$ times ${{ slant.show.across }}$. To reach the $x$ axis it has to slide by ${{ slant.show.need }}$:
{%- endif %}

$$
k \cdot {{ slant.show.across }} = {{ slant.show.need }} \qquad k = {{ slant.show.k }}
$$

$$
S = {{ slant.show.S | tex }}
$$

{% if slant.axis == "x" -%}
The factor is a slide along $x$ for each unit of $y$. The stroke leans ${{ slant.show.lean }}$ of a unit off the upright for each unit of $y$, and the shear takes exactly that back. So the stroke now ends at ${{ slant.show.landed }}$.{% if slant.frame == "image" %} On the screen the stroke goes up, so its $y$ is negative, and that minus sign goes into the factor.{% endif %}
{%- else -%}
The factor is a slide along $y$ for each unit of $x$. The baseline is ${{ slant.show.lean }}$ of a unit off the level for each unit of $x$, and the shear takes exactly that back. So the baseline now ends at ${{ slant.show.landed }}$.
{%- endif %}

Your point is $Q = {{ slant.show.on_basis }}$, and it lands on

$$
S\,Q = {{ slant.show.on_columns }} = {{ slant.show.image | tex }}
$$

![Left: the writing and $Q$ before the shear. Right: after it, {% if slant.axis == "x" %}the strokes stand upright{% else %}the baseline is level{% endif %}, and $Q$ has moved to $SQ$.](figure:deskew)

## Three slips

**The factor in the other corner.** The matrix

$$
{{ slant.show.transposed | tex }}
$$

is a shear along the ${{ slant.other_axis }}$ axis. Its columns say so: it leaves $e_{{ 2 if slant.axis == "x" else 1 }}$ in place and moves $e_{{ 1 if slant.axis == "x" else 2 }}$ off the ${{ slant.axis }}$ axis, the axis your shear leaves alone. It would send your point to ${{ slant.show.slid }}$. You do not need to memorise which corner holds the factor: ask which basis vector moves, and write its landing point in its column.

**The sign.** ${{ slant.show.minus_k }}$ is the slant that the {{ "stroke" if slant.axis == "x" else "baseline" }} already has, and the shear has to undo it. With that factor, $T$ slides the wrong way and lands on ${{ slant.show.doubled }}$, twice as far off the axis as before.

**The ratio upside down.** {% if slant.axis == "x" %}The factor is a slide along $x$ for each unit of $y$, so the $y$ of $T$ goes below the fraction line.{% else %}The factor is a slide along $y$ for each unit of $x$, so the $x$ of $T$ goes below the fraction line.{% endif %} With ${{ slant.show.upside }}$, $T$ lands on ${{ slant.show.flipped }}$.

## What a shear keeps

{% if slant.axis == "x" -%}
The stroke was ${{ slant.show.length }}$ long and is now ${{ slant.show.kept }}$ long: a shear changes lengths, and angles too. But a shear along $x$ changes no $y$ coordinate, so every letter keeps its height and the baseline stays where it was. A turn could also set the stroke upright, but it would tilt the baseline by the same angle. That is why slanted writing is sheared and not turned.
{%- else -%}
The baseline was ${{ slant.show.length }}$ long and is now ${{ slant.show.kept }}$ long: a shear changes lengths, and angles too. But a shear along $y$ changes no $x$ coordinate, so the upright strokes stay upright and every letter keeps its place along the line. A turn could also level the baseline, but it would tilt the upright strokes by the same angle.
{%- endif %}

![The same writing straightened two ways: by your shear (left) and by a turn (right). {% if slant.axis == "x" %}The shear keeps the baseline (gray) level; the turn tilts it.{% else %}The shear keeps the strokes upright; the turn tilts them.{% endif %}](figure:shear_or_turn)

A shear keeps areas, though: the unit square becomes a parallelogram with the same base and the same height. A turn and a mirror keep lengths, angles and areas. The scaling of checkpoint 3 keeps only the angles.

Try it below: the widget starts with your $S$, on one {% if slant.axis == "x" %}stroke{% else %}piece of baseline{% endif %} of the writing, drawn smaller. Drag the {% if slant.axis == "x" %}orange tip back to $(0, 1)$, where $e_2$ was{% else %}blue tip back to $(1, 0)$, where $e_1$ was{% endif %}, and the slant comes back.

![Your $S$ as a map of the {% if slant.frame == "paper" %}paper{% else %}scan{% endif %}, with $y$ {{ slant.y }}. The blue arrow is where $e_1$ lands, the orange one where $e_2$ lands.](figure:deskew_widget)

<!-- page -->

## Where vision builds and reads matrices this way

**Data augmentation.** Before a training step, a pipeline picks a random angle, perhaps a flip, sometimes a small shear and a scale. It builds the matrix of each from where the map sends $e_1$ and $e_2$, as you did. The image is resampled through the matrix (*Affine Warp* does that part, with a matrix it is given), and every label made of points goes through the same matrix.

**Reading an estimate.** When a tracker or a matcher fits a similarity transform, its answer is the matrix of checkpoint 3 plus a shift. The scale is the length of the first column, and the angle is `atan2(b, a)`. Keypoints of the SIFT kind each carry a size and an orientation, so one matched pair already suggests both numbers: the ratio of the two sizes, and the difference of the two orientations.

**Straightening.** Checkpoint 4 measured the slant on one stroke. A recogniser of handwritten digits measures it on the whole image, with the second moments of *Blob Centroid and Orientation*: it shears along $x$ by the factor $-\mu_{11} / \mu_{02}$. For a single stroke from the origin to $(c, h)$ that is $-c / h$, the factor that sets the stroke upright. Deskewing digits like this is a classic step before recognition.

**The direction of $y$.** Images have $y$ down; squared paper and most textbooks have $y$ up. The same matrix turns one way to the eye in the first and the other way in the second. Libraries also differ in which sense they call a positive angle. The check costs one product: send $e_1$ through the matrix and see where it lands.

Whatever the transform, the two questions stay the same: where does $e_1$ go, and where does $e_2$ go? Put the two answers side by side, and you have the matrix. This problem left out doing one transform after another, and turning about a point that is not the origin. Both come later in this block.
