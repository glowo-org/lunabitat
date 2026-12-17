## Step by step

You can read each step's determinant off what the step does to the unit square.

{% for s in chain.steps -%}
{% if s.kind == "turn" -%}
- **The turn $R$: $1$.** A turn moves the sheet without stretching it and without turning it over, whatever the angle. In numbers: the matrix of a turn by $\theta$ has the determinant $\cos^2\theta + \sin^2\theta = 1$. You never had to look up ${{ s.deg }}^\circ$.
{% elif s.kind == "zoom" -%}
- **The zoom $Z$: ${{ s.det }}$.** Every length is multiplied by ${{ s.factor_tex }}$, and an area has two lengths in it. The unit square becomes a square with the side ${{ s.factor_tex }}$, so its area is ${{ s.factor_tex }} \cdot {{ s.factor_tex }} = {{ s.det }}$. Counting the factor only once is the easiest slip on this page.
{% elif s.kind == "mirror" -%}
- **The mirror $F$: $-1$.** A mirror changes no length and no area, and it turns the sheet over. {% if s.line == "left-right" %}Its matrix has $-1$ and $1$ on the diagonal and zeros elsewhere.{% elif s.line == "up-down" %}Its matrix has $1$ and $-1$ on the diagonal and zeros elsewhere.{% else %}In numbers: the matrix of the mirror in a line at the angle $\varphi$ has the determinant $-\cos^2 2\varphi - \sin^2 2\varphi = -1$, whatever the line.{% endif %}
{% elif s.kind == "shear" -%}
- **The shear $S$: $1$.** Its matrix is ${{ s.matrix | tex }}$, with the determinant ${% if s.axis == "x" %}1 \cdot 1 - {{ "(" ~ s.factor_tex ~ ")" if s.factor[0] < 0 else s.factor_tex }} \cdot 0{% else %}1 \cdot 1 - 0 \cdot {{ "(" ~ s.factor_tex ~ ")" if s.factor[0] < 0 else s.factor_tex }}{% endif %} = 1$. The unit square becomes a parallelogram with the same base and the same height. The factor ${{ s.factor_tex }}$ says how far things slide, not how much they grow.
{% else -%}
- **The map $B$: ${{ s.det }}$.** Here you can only read the entries: ${{ s.det_work }} = {{ s.det }}$.
{% endif -%}
{% endfor %}

![The pipeline step by step: what all the steps so far have made of the unit square and the letter F, each panel at its own scale. The square is blue while the determinant so far is positive, and red while it is negative. Some of these shapes may be very thin, so the small F in the corner of each panel shows how the picture reads after these steps: as it is, or mirrored.](figure:pipeline_running)

For the whole pipeline:

$$
\det M = {{ chain.show.det_names }} = {{ chain.show.det_values }} = {{ chain.show.det }}
$$

The numbers are multiplied, not added. Their sum, ${{ chain.show.sum_work }} = {{ chain.show.sum }}$, means nothing.

## What the order did not change

Put the same steps in another order and $M$ is another matrix: *Order of Composition* was all about that. But its determinant stays the same, because numbers can be multiplied in any order:

$$
\det(AB) = \det A \cdot \det B = \det(BA) \qquad \text{even though} \qquad AB \ne BA
$$

In whatever order your {{ chain.steps | length }} steps come, the pipeline multiplies areas by ${{ chain.show.size }}$ and {% if chain.show.negative %}mirrors the picture{% else %}does not mirror the picture{% endif %}.

## A factor in front of a matrix

The zoom is the matrix $c\,I$ with $c = {{ chain.show.zoom }}$. And $c\,I$ times any matrix $A$ is $c\,A$: every entry multiplied by $c$. So the determinant of the zoom gives a rule about factors:

$$
\det(c\,A) = c^2 \det A \qquad \text{for two rows and two columns}
$$

Each of the two columns carries the factor, so the parallelogram on them grows in both directions. With $c = -1$ the rule says $\det(-I) = 1$, not $-1$. That is right: $-I$ is the half turn, and a turn mirrors nothing.

## The ellipse

The disc had the area $\pi \cdot {{ chain.r }}^2 = {{ chain.show.disc_before }}\,\pi$. Its image has the area

$$
\lvert \det M \rvert \cdot {{ chain.show.disc_before }}\,\pi = {{ chain.show.disc_tex }}
$$

![Your disc, with a letter F inside it, and the ellipse that the pipeline makes of both. Beside the ellipse, the disc again (dashed) at the same scale: next to a long ellipse it can be only a small ring at the centre. The small F in the corner shows how the picture inside reads: {% if chain.show.negative %}mirrored in the ellipse, the minus sign of $\det M${% else %}the right way round in both{% endif %}.](figure:disc_to_ellipse)

An ellipse has no corners to push through a matrix, and you never had to find where its axes point. The determinant scales the area of every shape, because every shape is made of small squares.

An area on paper has no sign, so only the size of the determinant counts here. {% if chain.show.negative %}The minus sign of your $\det M$ does not show in the outline of the ellipse. It shows in the picture inside it, which is mirrored.{% else %}Your $\det M$ is positive: the mirror turned the picture over, and the map $B$ turned it over once more. After two flips, the picture inside the ellipse reads the right way again.{% endif %}

<!-- page -->

## What vision reads off this number

**Is it a mirror?** Match points on an object in two frames, and fit the best turn between them. The usual recipe returns a matrix that keeps every length and every angle, and sometimes that matrix has the determinant $-1$. Then it is a mirror, not a turn: no real movement of a rigid object can produce it. This happens when the matches are poor, or when the points lie almost on a line. So code checks the sign of the determinant of every "rotation" it estimates, and repairs or rejects the ones that flip.

**Does it shrink?** Your pipeline multiplies areas by ${{ chain.show.size }}$. {% if chain.show.shrinks -%}
So one pixel of the output stands for ${{ chain.show.per_output }}$ pixels of the source. A warp that reads the source at one point per output pixel misses most of them, and fine patterns come out as patterns that were never there (aliasing). The cure is to blur the source first, so that each point it reads is already an average of its neighbours. *Gaussian Pyramid* did this for the zoom by $\tfrac{1}{2}$, whose determinant is $\tfrac{1}{4}$: four pixels for one.
{%- else -%}
So one pixel of the source is spread over ${{ chain.show.size }}$ pixels of the output, and interpolation fills them in: nothing is lost, and nothing is gained either. The dangerous pipelines have $\lvert \det M \rvert < 1$. There one pixel of the output stands for several pixels of the source, a warp that reads the source at one point per output pixel misses some of them, and the source has to be blurred first. *Gaussian Pyramid* did this for the zoom by $\tfrac{1}{2}$, whose determinant is $\tfrac{1}{4}$: four pixels for one.
{%- endif %}

## Next

How much a map scales is half of the story. The loop that fills the output image needs the way back.
