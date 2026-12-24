---
title: Where is the camera?
kind: answer
fields: [origin, ray]
label_origin: "{% if pose.mode == 'w2c' %}The place $C$ of the camera in world coordinates, for the pose $X_{\text{cam}} = R\,X_{\text{world}} + t$ with $R = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ and $t = ({{ pose.v | join(', ') }})$: its three entries from top to bottom{% else %}The world's origin in camera coordinates (the $t$ of $X_{\text{cam}} = R\,X_{\text{world}} + t$), for the pose $X_{\text{world}} = Q\,X_{\text{cam}} + C$ with $Q = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ and $C = ({{ pose.v | join(', ') }})$: its three entries from top to bottom{% endif %}"
label_ray: "{% if pose.mode == 'w2c' %}The direction that is $d = ({{ pose.d | join(', ') }})$ in camera coordinates, written in world coordinates{% else %}The direction that is $d = ({{ pose.d | join(', ') }})$ in world coordinates, written in camera coordinates{% endif %}: its three entries from top to bottom"
---
The **pose** of a camera leads from the world into the camera, with a rotation $R$ and a translation $t$:

$$
X_{\text{cam}} = R\,X_{\text{world}} + t
$$

You put in a point by its world coordinates, and you get the same point in camera coordinates: how far it is to the right of the camera, below it, and in front of it.

It is tempting to read $t$ as the place of the camera. But put in the world's origin: $X_{\text{world}} = 0$ gives $X_{\text{cam}} = t$. So $t$ is **the world's origin, as the camera sees it**. The camera itself is the one point $C$ whose camera coordinates are all zero:

$$
R\,C + t = 0
$$

![A camera on a floor plan, at $C = (5, 0)$, with $t = (-4, 3)$. From the camera, the dashed path goes $-4$ along $x_c$ and $+3$ along $y_c$ to the world's origin. The red circle is $-t$, counted along the world's axes: the camera is not there either.](figure:floor_plan)

A pose moves points. A **direction** is the way from one point to another, such as the ray along which a pixel looks. For two points $A$ and $B$,

$$
(R\,A + t) - (R\,B + t) = R\,(A - B)
$$

The translation drops out: a direction is only turned.
{% if pose.mode == 'w2c' %}
## Your camera

Here is the pose of one photo, in the form above. The $z$ axis of the world points up.

$$
R = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad t = {{ pose.v | tex }}
$$

One pixel of the photo looks along this direction, in camera coordinates:

$$
d = {{ pose.d | tex }}
$$

![Your scene in camera coordinates: the camera (the small triangle marks the top of its image), the dashed arrow $t$ to the world's origin, and $d$ in green. The coloured arrows are the world's axes, and the gray square is a piece of the ground.](figure:your_pose)

## Task

1. Find $C$, the place of the camera in world coordinates.
2. Find the direction of that pixel in world coordinates.

## What to submit

- $C$: its three entries from top to bottom.
- The direction in world coordinates: its three entries from top to bottom. Do not change its length.
{% else %}
## The pose, stored the other way

Many files, such as the flight logs of drones, store a pose the other way round. Their matrix leads out of the camera:

$$
X_{\text{world}} = Q\,X_{\text{cam}} + C
$$

In this form the translation **is** the place of the camera: $X_{\text{cam}} = 0$ gives $C$. Here is the pose of one photo from a drone, stored this way. The $z$ axis of the world points up.

$$
Q = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad C = {{ pose.v | tex }}
$$

The log also has the direction in which the drone flies, in world coordinates:

$$
d = {{ pose.d | tex }}
$$

![Your scene in world coordinates: the dashed arrow $C$ to the camera (the small triangle marks the top of its image), and $d$ in green. The coloured arrows are the camera's axes, and the gray square is a piece of the ground.](figure:your_pose)

Your own code needs the pose that leads into the camera, $X_{\text{cam}} = R\,X_{\text{world}} + t$.

## Task

1. Find its $t$: the world's origin in camera coordinates.
2. Find the direction in which the drone flies, in camera coordinates.

## What to submit

- $t$: its three entries from top to bottom.
- The direction in camera coordinates: its three entries from top to bottom. Do not change its length.
{% endif %}
All entries are whole numbers.

<!-- hints -->
A rotation: what is ${{ 'R' if pose.mode == 'w2c' else 'Q' }}^\top {{ 'R' if pose.mode == 'w2c' else 'Q' }}$?
<!-- /hints -->

## Note

A rotation keeps lengths, so your first answer is as long as ${{ 't' if pose.mode == 'w2c' else 'C' }}$, and your second as long as $d$. Use this as a check, but it does not catch ${{ '-t' if pose.mode == 'w2c' else '-C' }}$, which has the same length too.
