---
title: "Orthogonal matrices: where the camera stands"
kind: answer
skills: [orthogonal-matrix]
fields: [origin, point]
label_origin: "{% if pose.mode == 'into' %}The place of the camera in marker coordinates, for the pose $X_c = R\,X_m + t$ with $R = \tfrac{1}{ {{ k4.den }} } {{ k4.N | tex }}$ and $t = ({{ pose.v | join(', ') }})${% else %}The corner $o$ of the marker in camera coordinates, for the pose $X_c = R\,(X_m - C)$ with $R = \tfrac{1}{ {{ k4.den }} } {{ k4.N | tex }}$ and $C = ({{ pose.v | join(', ') }})${% endif %}: its three entries from top to bottom"
label_point: "The marker coordinates of the point $P$ that has the camera coordinates $({{ pose.P | join(', ') }})$: its three entries from top to bottom"
---
The rotation that you found:

$$
R = \frac{1}{ {{ k4.den }} } {{ k4.N | tex }}
$$

Its columns are the three axes of the marker, written in camera coordinates: the first edge, the second edge, and the normal of the marker's face.

## Two frames

A point of space now has two sets of coordinates.

- **Marker coordinates** $X_m$ start at the corner $o$ of the marker and count along those three axes. One unit is the side of the marker.
- **Camera coordinates** $X_c$ start at the camera: $x$ to the right, $y$ down, $z$ forward. They use the same unit.

{% if pose.mode == "into" -%}
The program stores the **pose** of the marker as the rotation $R$ and a translation $t$. They lead from marker coordinates into camera coordinates:

$$
X_c = R\,X_m + t \qquad t = {{ pose.v | tex }}
$$

A depth sensor on the camera has measured one more point, the tip of a tool that is held over the sheet. In camera coordinates it is

$$
P = {{ pose.P | tex }}
$$

![Your scene in camera coordinates. The camera is at the origin and looks along $z_c$; the small triangle marks the top of its image. The dashed arrow $t$ leads to the corner $o$ of the marker. The coloured arrows there are the marker's three axes, the columns of $R$. The dark square is the marker, on a piece of its sheet. The green point is $P$.](figure:your_scene)

## What to submit

- The place of the camera in marker coordinates: its three entries from top to bottom.
- The marker coordinates of $P$: its three entries from top to bottom.
{%- else -%}
The program stores the **pose** as the rotation $R$ and the place $C$ of the camera, which it gives in marker coordinates. They lead from marker coordinates into camera coordinates:

$$
X_c = R\,(X_m - C) \qquad C = {{ pose.v | tex }}
$$

A depth sensor on the camera has measured one more point, the tip of a tool that is held over the sheet. In camera coordinates it is

$$
P = {{ pose.P | tex }}
$$

![Left: your scene in marker coordinates. The dark square is the marker, on a piece of its sheet, with its corner $o$ at the origin and its three axes in colour. The dashed arrow $C$ leads to the camera, which looks along $z_c$; the small triangle marks the top of its image. Right: the point $P$ as the camera measures it, in camera coordinates.](figure:your_scene)

## What to submit

- The corner $o$ of the marker in camera coordinates: its three entries from top to bottom.
- The marker coordinates of $P$: its three entries from top to bottom.
{%- endif %}

All six entries are whole numbers.
