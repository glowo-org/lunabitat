---
title: Where is the camera?
kind: answer
fields: [origin, ray]
label_origin: "{% if pose.mode == 'w2c' %}The place $C$ of the camera in world coordinates, for the pose $X_{\text{cam}} = R\,X_{\text{world}} + t$ with $R = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ and $t = ({{ pose.v | join(', ') }})$: its three entries from top to bottom{% else %}The world's origin in camera coordinates (the $t$ of $X_{\text{cam}} = R\,X_{\text{world}} + t$), for the pose $X_{\text{world}} = Q\,X_{\text{cam}} + C$ with $Q = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ and $C = ({{ pose.v | join(', ') }})$: its three entries from top to bottom{% endif %}"
label_ray: "{% if pose.mode == 'w2c' %}The direction that is $d = ({{ pose.d | join(', ') }})$ in camera coordinates, written in world coordinates{% else %}The direction that is $d = ({{ pose.d | join(', ') }})$ in world coordinates, written in camera coordinates{% endif %}: its three entries from top to bottom"
---
## A pose leads into the camera

A camera stands somewhere in the world and looks somewhere. Its **pose** says how, with a rotation $R$ and a translation $t$:

$$
X_{\text{cam}} = R\,X_{\text{world}} + t
$$

You put in a point by its world coordinates, and you get the same point in camera coordinates: how far it is to the right of the camera, how far below it, and how far in front of it. The world has its $z$ axis pointing up.

## What $t$ is, and what it is not

Start in the plane, with a camera on a floor plan. It has two axes of its own, $x_c$ and $y_c$, and its pose is

$$
X_{\text{cam}} = \begin{bmatrix} 0.8 & 0.6 \\ -0.6 & 0.8 \end{bmatrix} X_{\text{world}} + \begin{bmatrix} -4 \\ 3 \end{bmatrix}
$$

![A camera on a floor plan. It stands at $C$ and has the axes $x_c$ and $y_c$. The dashed path leads from the camera to the world's origin: $-4$ along $x_c$, then $+3$ along $y_c$.](figure:floor_plan)

Put the world's origin into the pose: $X_{\text{world}} = (0, 0)$ gives $X_{\text{cam}} = t$. So $t$ is **the world's origin, as the camera sees it**. Follow the dashed path in the picture: from the camera, go $-4$ along $x_c$ and then $+3$ along $y_c$, and you stand on the world's origin.

So $t$ is not the place of the camera. The point $-t = (4, -3)$ is not the place of the camera either: look at the red circle. It has the right distance from the origin, 5, but the numbers $-4$ and $3$ were counted along the camera's axes, and the red circle counts them along the world's axes.

Where is the camera, then? It is the one point whose camera coordinates are all zero:

$$
R\,C + t = 0
$$

In the plan, $C = (5, 0)$. Check it: $R\,C = (4, -3)$, and $(4, -3) + (-4, 3) = (0, 0)$.

To get $C$ out of this equation you have to undo $R$. Checkpoint 1 said how to undo a rotation.

## Points and directions

A pose moves points. A **direction** is something else: the way from one point to another, such as the ray along which a pixel looks. Take two points $A$ and $B$ and put both through the pose. The way from one to the other becomes

$$
(R\,A + t) - (R\,B + t) = R\,(A - B)
$$

The translation drops out. A direction has no place, so it is only turned.

<!-- page -->
{% if pose.mode == 'w2c' %}
## Your camera

A program that rebuilds a scene from photos, such as COLMAP, stores one pose for each photo, in the form above. Here is the pose of one photo:

$$
X_{\text{cam}} = R\,X_{\text{world}} + t \qquad R = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad t = {{ pose.v | tex }}
$$

![Your scene in camera coordinates. The camera is at the origin and looks along $z_c$; the small triangle marks the top of its image. The dashed arrow $t$ leads to the world's origin. The coloured arrows there are the world's axes $x_w$, $y_w$, $z_w$, which are the columns of $R$, and the gray square is a piece of the ground.](figure:your_pose)

One pixel of the photo looks along the direction

$$
d = {{ pose.d | tex }}
$$

in camera coordinates: the green arrow.

## Task

1. Find $C$, the place of the camera in world coordinates.
2. Find the direction of that pixel in world coordinates.

## What to submit

- $C$: its three entries from top to bottom.
- The direction in world coordinates: its three entries from top to bottom. Do not change its length.

Both are whole numbers.
{% else %}
## The pose, stored the other way

Many files store a pose the other way round. NeRF datasets do, and so do the flight logs of drones. Their matrix leads out of the camera:

$$
X_{\text{world}} = Q\,X_{\text{cam}} + C
$$

Put in $X_{\text{cam}} = (0, 0, 0)$, the camera itself, and you get $C$: in this form the translation **is** the place of the camera. And the columns of $Q$ are the camera's three axes, in world coordinates.

Here is the pose of one photo from a drone, stored this way:

$$
Q = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad C = {{ pose.v | tex }}
$$

![Your scene in world coordinates. The gray square is a piece of the ground at the world's origin. The dashed arrow $C$ leads to the camera, which looks along $z_c$; the small triangle marks the top of its image. The coloured arrows are the camera's axes $x_c$, $y_c$, $z_c$, which are the columns of $Q$.](figure:your_pose)

Your own code projects points as *Pinhole Camera Projection* does, so it needs the pose that leads into the camera, $X_{\text{cam}} = R\,X_{\text{world}} + t$. Its $t$ is the world's origin in camera coordinates.

The flight log also records the direction in which the drone flies:

$$
d = {{ pose.d | tex }}
$$

in world coordinates: the green arrow.

## Task

1. Find $t$: the world's origin in camera coordinates.
2. Find the direction in which the drone flies, in camera coordinates.

## What to submit

- $t$: its three entries from top to bottom.
- The direction in camera coordinates: its three entries from top to bottom. Do not change its length.

Both are whole numbers.
{% endif %}
## Note

A rotation keeps lengths. {% if pose.mode == 'w2c' %}So the camera is as far from the world's origin as the world's origin is from the camera: your first answer has the same length as $t$.{% else %}So the world's origin is as far from the camera as the camera is from the world's origin: your first answer has the same length as $C$.{% endif %} In the same way your second answer has the same length as $d$. Use both as a check, but the check does not catch {% if pose.mode == 'w2c' %}$-t${% else %}$-C${% endif %}, which has the same length too.
