---
title: "Basis: the marker in the image"
kind: answer
skills: [basis]
fields: [c, pixel]
label_c: "The marker coordinates $c$ of the pixel $q = ({{ q | join(', ') }})$, on the marker with {% if given == 'edges' %}its corner at the pixel $o = ({{ o | join(', ') }})$ and the edges $e_1 = {{ e1 | tex }}$, $e_2 = {{ e2 | tex }}${% else %}the corners $p_0 = ({{ corners[0] | join(', ') }})$, $p_1 = ({{ corners[1] | join(', ') }})$ and $p_2 = ({{ corners[2] | join(', ') }})${% endif %}: $c_1$, counted along the first edge, in the top box, and $c_2$, counted along the second edge, in the bottom box"
label_pixel: "The pixel of the point with the marker coordinates $\left({{ k1.at | join(', ') }}\right)$ on the same marker: its $x$ in the top box, its $y$ in the bottom box"
---
A detector has found a square marker in an image. The marker is far from the camera, so it is small in the image, and its outline is a parallelogram: seen from far away, parallel edges stay parallel. A real marker covers many more pixels. Yours is tiny, so that the numbers stay small.

{% if given == "edges" -%}
The detector reports one corner of the marker, the pixel $o$, and the two edges that start at that corner, as vectors of the image:

$$
o = ({{ o | join(", ") }}) \qquad e_1 = {{ e1 | tex }} \qquad e_2 = {{ e2 | tex }}
$$

![Your marker in the image: its corner $o$, its two edges, and the pixel $q$.](figure:your_marker)
{%- else -%}
The detector reports three corners of the marker, as pixels:

$$
p_0 = ({{ corners[0] | join(", ") }}) \qquad p_1 = ({{ corners[1] | join(", ") }}) \qquad p_2 = ({{ corners[2] | join(", ") }})
$$

Two edges of the marker start at $p_0$. The first edge ends at $p_1$, and the second edge ends at $p_2$.

![Your marker in the image: the three corners that the detector reports, and the pixel $q$.](figure:your_marker)
{%- endif %}

## Marker coordinates

The marker has coordinates of its own. They count **edges** from the corner {{ "$o$" if given == "edges" else "$p_0$" }}: the point $(c_1, c_2)$ lies $c_1$ edges along the first edge and $c_2$ edges along the second. So that corner is $(0, 0)$, the far end of the first edge is $(1, 0)$, and the far end of the second edge is $(0, 1)$.

These coordinates go on beyond the marker, over the whole sheet that it is printed on. They can be negative, and they can be fractions.

Two more things are on the sheet. A drop of ink is seen at the pixel $q = ({{ q | join(", ") }})$. And a small cross is printed at the marker coordinates $\left({{ k1.at | join(", ") }}\right)$.

## What to submit

- The marker coordinates of the pixel $q$: $c_1$ in the top box, $c_2$ in the bottom box. Type a fraction as it is, for example `9/7`.
- The pixel of the cross: its $x$ in the top box, its $y$ in the bottom box. A coordinate can end in a half: type it as `25/2` or as `12.5`.

Both must be exact.
