## One arrow stays, one slides

{% if slant.axis == "x" -%}
$e_1$ lies on the $x$ axis, which the shear leaves alone: it stays at $(1, 0)$. $e_2 = (0, 1)$ has $y = 1$, so it slides by $k$ and lands on $(k, 1)$. Whatever the factor is, a shear along $x$ has the matrix

$$
\begin{bmatrix} 1 & k \\ 0 & 1 \end{bmatrix}
$$
{%- else -%}
$e_2$ lies on the $y$ axis, which the shear leaves alone: it stays at $(0, 1)$. $e_1 = (1, 0)$ has $x = 1$, so it slides by $k$ and lands on $(1, k)$. Whatever the factor is, a shear along $y$ has the matrix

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
The factor is a slide along $x$ per unit of $y$. The stroke is off the upright by ${{ slant.show.lean }}$ of a unit for each unit of $y$, and the shear takes exactly that back, so the stroke now ends at ${{ slant.show.landed }}$.{% if slant.frame == "image" %} On the screen the stroke goes up, where $y$ is negative, and that sign is part of the factor.{% endif %}
{%- else -%}
The factor is a slide along $y$ per unit of $x$. The baseline is off the level by ${{ slant.show.lean }}$ of a unit for each unit of $x$, and the shear takes exactly that back, so the baseline now ends at ${{ slant.show.landed }}$.
{%- endif %}

Your point is $Q = {{ slant.show.on_basis }}$, and it lands on

$$
S\,Q = {{ slant.show.on_columns }} = {{ slant.show.image | tex }}
$$

## Three slips

**The factor in the other corner.** The matrix

$$
{{ slant.show.transposed | tex }}
$$

is a shear along the ${{ slant.other_axis }}$ axis. Its columns say so: it leaves $e_{{ 2 if slant.axis == "x" else 1 }}$ in place and takes $e_{{ 1 if slant.axis == "x" else 2 }}$ off the ${{ slant.axis }}$ axis, the axis your shear leaves alone. It would send your point to ${{ slant.show.slid }}$. Which corner holds the factor needs no memorising: ask which basis vector moves, and write its landing point in its column.

**The sign.** ${{ slant.show.minus_k }}$ is the slant that the {{ "stroke" if slant.axis == "x" else "baseline" }} has, and the shear has to undo it. With that factor $T$ slides the wrong way and lands on ${{ slant.show.doubled }}$, twice as far off the axis as it was.

**The ratio upside down.** {% if slant.axis == "x" %}The factor is a slide along $x$ per unit of $y$, so the $y$ of $T$ is the denominator.{% else %}The factor is a slide along $y$ per unit of $x$, so the $x$ of $T$ is the denominator.{% endif %} With ${{ slant.show.upside }}$, $T$ lands on ${{ slant.show.flipped }}$.

## What a shear keeps

{% if slant.axis == "x" -%}
The stroke had the length ${{ slant.show.length }}$ and now has the length ${{ slant.show.kept }}$: a shear changes lengths, and angles too. But a shear along $x$ changes no $y$ coordinate, so every letter keeps its height and the baseline stays where it was. A turn could also set the stroke upright, but it would tilt the baseline by the same angle. That is why slanted writing is sheared and not turned.
{%- else -%}
The baseline had the length ${{ slant.show.length }}$ and now has the length ${{ slant.show.kept }}$: a shear changes lengths, and angles too. But a shear along $y$ changes no $x$ coordinate, so the upright strokes stay upright and every letter keeps its place along the line. A turn could also level the baseline, but it would tilt the upright strokes by the same angle.
{%- endif %}

A shear changes no area either: the unit square becomes a parallelogram with the same base and the same height. A turn and a mirror keep lengths, angles and areas. The scaling of checkpoint 3 keeps the angles only.

<!-- page -->

## Where vision builds and reads matrices this way

**Data augmentation.** Before a training step, a pipeline draws a random angle, perhaps a flip, sometimes a small shear and a scale. It builds the matrix of each from where the map sends $e_1$ and $e_2$, as you did. The image is resampled through the matrix (*Affine Warp* does that part, with a matrix that is handed to it), and every label made of points goes through the same matrix.

**Reading an estimate.** When a tracker or a matcher fits a similarity transform, its answer is the matrix of checkpoint 3 and a shift. The scale is the length of the first column and the angle is `atan2(b, a)`. Keypoints of the SIFT kind carry a size and an orientation each, so one matched pair already proposes both numbers: the ratio of the two sizes and the difference of the two orientations.

**Straightening.** Checkpoint 4 measured the slant on one stroke. A recogniser of handwritten digits measures it on the whole image, with the second moments of *Blob Centroid and Orientation*: it shears along $x$ by the factor $-\mu_{11} / \mu_{02}$. For a single stroke from the origin to $(c, h)$ that is $-c / h$, the factor that sets the stroke upright. Deskewing digits in this way is a classic step before recognition.

**The direction of $y$.** Images have $y$ down, squared paper and most textbooks have $y$ up, and the same matrix turns one way to the eye in the first and the other way in the second. Libraries also differ in which sense they call a positive angle. The check costs one product: send $e_1$ through the matrix and see where it lands.

Whatever the transform, the two questions stay the same: where does $e_1$ go, and where does $e_2$ go? The two answers, side by side, are the matrix. This problem left out doing one transform after another, and turning about a point that is not the origin. Both come later in this block.
