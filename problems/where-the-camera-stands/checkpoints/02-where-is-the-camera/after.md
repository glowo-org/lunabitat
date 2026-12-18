{%- if pose.mode == 'w2c' -%}
{%- set M, v, o, src, dst, sub = 'R', 't', 'C', 'camera', 'world', 'c' -%}
{%- else -%}
{%- set M, v, o, src, dst, sub = 'Q', 'C', 't', 'world', 'camera', 'w' -%}
{%- endif -%}
## Back {{ 'out of' if pose.mode == 'w2c' else 'into' }} the camera

{% if pose.mode == 'w2c' %}The camera is the point with the camera coordinates $(0, 0, 0)$:

$$
R\,C + t = 0 \qquad \text{so} \qquad R\,C = -t
$$
{% else %}The world's origin has the world coordinates $(0, 0, 0)$. Call its camera coordinates $t$, and put the two into the pose:

$$
Q\,t + C = 0 \qquad \text{so} \qquad Q\,t = -C
$$
{% endif %}
Now undo ${{ M }}$. It is a rotation, so its inverse is its transpose, and there is nothing to solve:

$$
{{ o }} = -{{ M }}^\top {{ v }}
$$

For your numbers,

$$
{{ M }}^\top = \frac{1}{ {{ pose.den }} } {{ k2.Nt | tex }}
$$

Each entry of ${{ M }}^\top {{ v }}$ is a **column** of ${{ M }}$ dotted with ${{ v }}$. Leave the $\tfrac{1}{ {{ pose.den }} }$ for the end:

$$
\begin{aligned} {{ k2.v_work[0] }} \\ {{ k2.v_work[1] }} \\ {{ k2.v_work[2] }} \end{aligned}
$$

Divide by ${{ pose.den }}$ and change the signs:

$$
{{ o }} = -\frac{1}{ {{ pose.den }} } {{ k2.Ntv | tex }} = {{ k2.origin | tex }}
$$

Check the length. For ${{ v }}$: ${{ k2.v_len }}$. For ${{ o }}$: ${{ k2.origin_len }}$. They agree, as they must: both vectors join the same two points, the camera and the world's origin, from opposite ends and in two frames.

## Two answers that look right

**The translation with its signs changed**, $-{{ v }} = ({{ k2.minus_v | join(", ") }})$. It has the right length. But the three numbers of ${{ v }}$ are counted along the axes of the {{ src }}, and the answer must be counted along the axes of the {{ dst }}. Changing the signs does not change the axes. It is the red circle of the floor plan.

**The matrix without its transpose:**

$$
-{{ M }}\,{{ v }} = {{ k2.straight | tex }}
$$

Here ${{ M }}$ is used as it is, and it leads the wrong way: ${{ M }}$ takes {{ dst }} coordinates and gives {{ src }} coordinates, and ${{ v }}$ is already in {{ src }} coordinates. {% if k2.straight_whole %}For your numbers it even comes out whole, and it has the right length too, so nothing warns you.{% else %}The fractions are a warning: your pose was made so that the right answer is whole.{% endif %}

## The direction

A direction is only turned, so the translation stays out of it:

$$
d_{\text{ {{- 'world' if pose.mode == 'w2c' else 'cam' -}} }} = {{ M }}^\top d
$$

The same three columns, dotted with $d$:

$$
\begin{aligned} {{ k2.d_work[0] }} \\ {{ k2.d_work[1] }} \\ {{ k2.d_work[2] }} \end{aligned}
$$

$$
{{ M }}^\top d = \frac{1}{ {{ pose.den }} } {{ k2.Ntd | tex }} = {{ k2.ray | tex }}
$$

Again the length is kept: ${{ k2.d_len }}$, and ${{ k2.ray_len }}$.

Subtracting ${{ v }}$ from $d$ first would have treated the direction as a point. {% if pose.mode == 'w2c' %}The pixel does see a point of the scene, but you were not told how far away it is. You know only the way to it, and a way has no place.{% else %}The drone passes through points as it flies, but $d$ does not say which ones. It says only the way the drone moves, and a way has no place.{% endif %}

<!-- page -->

## The same scene from the other side

![Your scene in {{ dst }} coordinates. {% if pose.mode == 'w2c' %}The gray square is a piece of the ground at the world's origin. The dashed arrow $C$ leads to the camera. The coloured arrows are the camera's axes, and the green arrow is the direction of the pixel.{% else %}The camera is at the origin and looks along $z_c$. The dashed arrow $t$ leads to the world's origin, with a piece of the ground. The coloured arrows are the world's axes, and the green arrow is the direction in which the drone flies.{% endif %}](figure:other_side)

Compare this picture with the one of the brief. It is the same scene. In the brief the {{ dst }}'s axes were the coloured ones, and they were the **columns** of ${{ M }}$. Now the {{ src }}'s axes are the coloured ones, and they are the **rows** of ${{ M }}$:

$$
x_{{ sub }} = {{ k2.rows[0] | tex }} \qquad y_{{ sub }} = {{ k2.rows[1] | tex }} \qquad z_{{ sub }} = {{ k2.rows[2] | tex }}
$$

So one matrix holds both frames. Read by columns, ${{ M }}$ shows the axes of the {{ dst }} as the {{ src }} sees them. Read by rows, it shows the axes of the {{ src }} as the {{ dst }} sees them. This works because the rows of an orthogonal matrix are orthonormal too, as checkpoint 1 found.

{% if pose.mode == 'w2c' %}You need one row of $R$ very often: the camera looks along its $z$ axis, so the **third row of $R$** is the direction in which the camera looks, in world coordinates: the $z_c$ above.{% else %}You need one column of $Q$ very often: the camera looks along its $z$ axis, so the **third column of $Q$** is the direction in which the camera looks, in world coordinates. In the pose that leads into the camera, $R = Q^\top$, the same three numbers are the third row.{% endif %}

## The inverse of a pose is a pose

Put the two results together. {% if pose.mode == 'w2c' %}From $X_{\text{cam}} = R\,X_{\text{world}} + t$ you get

$$
X_{\text{world}} = R^\top (X_{\text{cam}} - t) = R^\top X_{\text{cam}} + C \qquad C = -R^\top t
$$
{% else %}From $X_{\text{world}} = Q\,X_{\text{cam}} + C$ you get

$$
X_{\text{cam}} = Q^\top (X_{\text{world}} - C) = Q^\top X_{\text{world}} + t \qquad t = -Q^\top C
$$
{% endif %}
It has the same form as before: a rotation and a translation. The new rotation is the transpose, and the new translation is the old one, turned back and with its sign changed. Do the same once more and you are back where you started.

Both forms are in use. COLMAP and OpenCV store the pose that leads into the camera. NeRF datasets, Blender and most robots store the one that leads out of it, where the translation is the place of the camera. NeRF datasets and Blender often use other camera axes as well: $y$ points up, and the camera looks along $-z$. A loader that takes one for the other still runs, since both are a rotation with three more numbers. But every camera then stands at the wrong place: {% if pose.mode == 'w2c' %}at $t$, where it should stand at $-R^\top t${% else %}at $-Q^\top C$, where it should stand at $C${% endif %}. So before you use a pose from a file, ask which way it leads.

## Next

One camera and the world were two frames. The next checkpoint has three: two cameras, and the body that carries them.
