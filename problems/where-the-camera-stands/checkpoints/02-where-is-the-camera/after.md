{%- if pose.mode == 'w2c' -%}
{%- set M, v, o, src, dst = 'R', 't', 'C', 'camera', 'world' -%}
{%- else -%}
{%- set M, v, o, src, dst = 'Q', 'C', 't', 'world', 'camera' -%}
{%- endif -%}
## Back {{ 'out of' if pose.mode == 'w2c' else 'into' }} the camera

{% if pose.mode == 'w2c' %}The camera has the camera coordinates $(0, 0, 0)$, so $R\,C + t = 0$.{% else %}The world's origin has the world coordinates $(0, 0, 0)$ and the camera coordinates $t$, so $Q\,t + C = 0$.{% endif %} To get ${{ o }}$ out, undo ${{ M }}$. It is a rotation, so its transpose does that, and there is nothing to solve:

$$
{{ o }} = -{{ M }}^\top {{ v }} = -\frac{1}{ {{ pose.den }} } {{ k2.Nt | tex }} {{ pose.v | tex }} = {{ k2.origin | tex }}
$$

The direction is only turned, so the translation stays out of it:

$$
{{ M }}^\top d = \frac{1}{ {{ pose.den }} } {{ k2.Nt | tex }} {{ pose.d | tex }} = {{ k2.ray | tex }}
$$

![The same scene in {{ dst }} coordinates, with your two answers: the dashed arrow ${{ o }}$ and the green arrow. Now the coloured arrows are the axes of the {{ src }}.](figure:other_side)

## Why $-{{ v }}$ is not enough

$-{{ v }} = ({{ k2.minus_v | join(", ") }})$ is the right arrow, from {{ "the world's origin to the camera" if pose.mode == 'w2c' else "the camera to the world's origin" }}. But its numbers are counted along the axes of the {{ src }}, and ${{ o }}$ is counted along the axes of the {{ dst }}. The transpose is what changes the axes. Without it, $-{{ M }}\,{{ v }}$ turns the wrong way: ${{ M }}$ takes {{ dst }} coordinates, and ${{ v }}$ is in {{ src }} coordinates.

## The whole pose, turned round

The same two steps lead any point back: take the translation off, then undo the rotation.

{% if pose.mode == 'w2c' -%}
$$
X_{\text{world}} = R^\top (X_{\text{cam}} - t) = R^\top X_{\text{cam}} + C
$$
{%- else -%}
$$
X_{\text{cam}} = Q^\top (X_{\text{world}} - C) = Q^\top X_{\text{world}} + t
$$
{%- endif %}

So the inverse of a pose is a pose again. Both forms are in use: COLMAP and OpenCV store the one that leads into the camera, NeRF datasets and Blender the one that leads out of it. Code that takes one for the other still runs, and puts every camera in the wrong place. So ask of every pose which way it leads.

## Next

One camera and the world were two frames. The next checkpoint has three: two cameras, and the body that carries them.
