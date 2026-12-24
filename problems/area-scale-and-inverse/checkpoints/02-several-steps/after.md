## Multiply the steps

What a step does to the unit square gives you its determinant:

{% for s in chain.steps -%}
{% if s.kind == "turn" -%}
- **The turn $R$: $1$.** It moves the sheet without stretching it or turning it over, whatever the angle.
{% elif s.kind == "zoom" -%}
- **The zoom $Z$: ${{ s.det }}$.** Both sides of the square are multiplied by ${{ s.factor_tex }}$, so its area becomes ${{ s.factor_tex }} \cdot {{ s.factor_tex }} = {{ s.det }}$. Counting the factor only once is the easiest slip on this page.
{% elif s.kind == "mirror" -%}
- **The mirror $F$: $-1$.** It changes no area, and it turns the sheet over.
{% elif s.kind == "shear" -%}
- **The shear $S$: $1$.** The square becomes a parallelogram with the same base and the same height. The factor ${{ s.factor_tex }}$ says how far things slide, not how much they grow.
{% else -%}
- **The map $B$: ${{ s.det }}$.** Here you read the entries: ${{ s.det_work }} = {{ s.det }}$.
{% endif -%}
{% endfor %}

![What all the steps so far have made of the unit square and the letter F, each panel at its own scale. The square is blue while the determinant so far is positive and red while it is negative. The small F in the corner shows whether the picture is mirrored.](figure:pipeline_running)

For the whole pipeline, multiply them:

$$
\det M = {{ chain.show.det_names }} = {{ chain.show.det_values }} = {{ chain.show.det }}
$$

The disc had the area $\pi \cdot {{ chain.r }}^2 = {{ chain.show.disc_before }}\,\pi$, so the ellipse has

$$
\lvert \det M \rvert \cdot {{ chain.show.disc_before }}\,\pi = {{ chain.show.disc_tex }}
$$

You never had to find where the ellipse points, or how long it is. {% if chain.show.negative %}The minus sign of your $\det M$ does not show in its outline, only in the picture inside it, which is mirrored.{% else %}Your $\det M$ is positive: the mirror turns the picture over, and so does the map $B$, so in the end it is not mirrored.{% endif %}

{% if chain.show.shrinks -%}
This number also warns you. Your pipeline shrinks, so one pixel of the output stands for ${{ chain.show.per_output }}$ pixels of the source, and a warp that reads the source at a single point misses part of what is there. That is why *Gaussian Pyramid* blurs before it shrinks.
{%- else -%}
This number can also warn you. When $\lvert \det M \rvert$ is below 1, which yours is not, one pixel of the output stands for several pixels of the source, and a warp that reads the source at a single point misses some of them. That is why *Gaussian Pyramid* blurs before it shrinks.
{%- endif %}

## Next

The determinant says how much a map scales. The loop that fills the output image also needs the way back.
