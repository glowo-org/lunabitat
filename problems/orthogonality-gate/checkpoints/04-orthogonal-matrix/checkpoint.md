---
title: "Orthogonal matrices: where the camera stands"
kind: answer
skills: [orthogonal-matrices]
fields: [origin, point]
label_origin: "{% if pose.mode == 'into' %}The place of the camera in marker coordinates, for the pose $X_c = R\,X_m + t$ with $R = \tfrac{1}{ {{ k4.den }} } {{ k4.N | tex }}$ and $t = ({{ pose.v | join(', ') }})${% else %}The corner $o$ of the marker in camera coordinates, for the pose $X_c = R\,(X_m - C)$ with $R = \tfrac{1}{ {{ k4.den }} } {{ k4.N | tex }}$ and $C = ({{ pose.v | join(', ') }})${% endif %}: its three entries from top to bottom"
label_point: "The marker coordinates of the point $P$ that has the camera coordinates $({{ pose.P | join(', ') }})$: its three entries from top to bottom"
---
The rotation that you found:

$$
R = \frac{1}{ {{ k4.den }} } {{ k4.N | tex }}
$$

Its columns are the three axes of the marker, written in camera coordinates: the first edge, the second edge, and the normal of the marker's face. A point of space now has two sets of coordinates:

- **Marker coordinates** $X_m$ start at the corner $o$ of the marker and count along those three axes. One unit is the side of the marker.
- **Camera coordinates** $X_c$ start at the camera and count along its axes, in the same unit.

{% if pose.mode == "into" -%}
The program stores the **pose** of the marker as the rotation $R$ and a translation $t$. They lead from marker coordinates into camera coordinates:

$$
X_c = R\,X_m + t \qquad t = {{ pose.v | tex }}
$$

A depth sensor on the camera has measured one more point $P$, the tip of a tool that is held over the sheet. In camera coordinates it is

$$
P = {{ pose.P | tex }}
$$

![Your scene in camera coordinates: the camera (the small triangle marks the top of its image), the dashed arrow $t$ to the corner $o$, and $P$ in green. The coloured arrows are the marker's axes, and the dark square is the marker on a piece of its sheet.](figure:your_scene)

## What to submit

- The place of the camera in marker coordinates: its three entries from top to bottom.
- The marker coordinates of $P$: its three entries from top to bottom.
{%- else -%}
The program stores the **pose** as the rotation $R$ and the place $C$ of the camera in marker coordinates. They lead from marker coordinates into camera coordinates:

$$
X_c = R\,(X_m - C) \qquad C = {{ pose.v | tex }}
$$

A depth sensor on the camera has measured one more point $P$, the tip of a tool that is held over the sheet. In camera coordinates it is

$$
P = {{ pose.P | tex }}
$$

![Left: your scene in marker coordinates, with the dashed arrow $C$ to the camera (the small triangle marks the top of its image). The coloured arrows are the marker's axes, and the dark square is the marker on a piece of its sheet. Right: the point $P$ as the camera measures it.](figure:your_scene)

## What to submit

- The corner $o$ of the marker in camera coordinates: its three entries from top to bottom.
- The marker coordinates of $P$: its three entries from top to bottom.
{%- endif %}

All six entries are whole numbers.
