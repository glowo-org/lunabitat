---
title: Three lamps
kind: answer
fields: [c, out]
label_c: "{% if light == 'forward' %}The coordinates $c$ of the lamp $l = {{ target | tex }}$ in the basis $l_1 = {{ lamps[0] | tex }}$, $l_2 = {{ lamps[1] | tex }}$, $l_3 = {{ lamps[2] | tex }}${% else %}The coordinates $c$ of the photo $P = {{ shot | tex }}$ in the basis $P_1 = {{ photos[0] | tex }}$, $P_2 = {{ photos[1] | tex }}$, $P_3 = {{ photos[2] | tex }}$, so that $P = c_1 P_1 + c_2 P_2 + c_3 P_3${% endif %}: $c_1$ in the top box, $c_2$ in the middle, $c_3$ in the bottom box"
label_out: "{% if light == 'forward' %}The photo under the lamp $l$, for the photos $P_1 = {{ photos[0] | tex }}$, $P_2 = {{ photos[1] | tex }}$, $P_3 = {{ photos[2] | tex }}$ of the lamps $l_1$, $l_2$, $l_3$: its four pixels, placed as in the photos{% else %}The lamp $l$ that gave the photo $P$, for the lamps $l_1 = {{ lamps[0] | tex }}$, $l_2 = {{ lamps[1] | tex }}$, $l_3 = {{ lamps[2] | tex }}$ of the photos $P_1$, $P_2$, $P_3$: its $x$ in the top box, its $y$ in the middle, its $z$ in the bottom box{% endif %}"
---
A matte object lies on a table: a pebble, a figure of clay. A camera above it does not move. You take a photo under one lamp, then under another. Later you want a photo under a lamp that you never switched on. *Image-based relighting* makes it from the photos you have. It does not need to know the shape of the object. It needs a basis.

## Mix the lamps, and you mix the photos

A lamp is a vector $l$. It points from the object towards the lamp, and its length is the strength of the lamp. The $x$ and $y$ axes lie on the table, and $z$ points up.

A pixel sees a small patch of the object. On a matte surface its brightness is a dot product $m \cdot l$, where the vector $m$ belongs to the patch. You never get to know $m$, and you do not need it: a dot product with a mix of lamps is the same mix of the dot products. That holds for every pixel, so it holds for the whole photo:

$$
\text{the photo under } c_1\,l_1 + c_2\,l_2 + c_3\,l_3 \quad \text{is} \quad c_1\,P_1 + c_2\,P_2 + c_3\,P_3
$$

Here $P_1$, $P_2$ and $P_3$ are the photos under the lamps $l_1$, $l_2$ and $l_3$. In this checkpoint a photo has four pixels, two rows of two: it is a vector with four entries that is written as a square. Photos are scaled and added pixel by pixel.

![An example with two lamps: the photo under the lamp $2\,l_1 - l_2$. A lamp cannot have negative strength, but a photo can be subtracted.](figure:example_relight)

The rule fails in shadow and on shiny surfaces. Here every lamp lights every pixel, and nothing is shiny.

## A basis of space

Three linearly independent vectors of space are a **basis of space**: none of them lies in the plane of the other two, and every vector of space has exactly one recipe with them. Your three lamps are such a basis.
{% if light == 'forward' %}
## Task

Your three lamps, and the photos they gave:

$$
l_1 = {{ lamps[0] | tex }} \qquad l_2 = {{ lamps[1] | tex }} \qquad l_3 = {{ lamps[2] | tex }}
$$

$$
P_1 = {{ photos[0] | tex }} \qquad P_2 = {{ photos[1] | tex }} \qquad P_3 = {{ photos[2] | tex }}
$$

Now a fourth lamp:

$$
l = {{ target | tex }}
$$

![Your three lamps over the table, and the fourth lamp $l$. The object is at the origin. Dashed lines lead from the lamps straight down to the table.](figure:your_lamps)

1. Find the coordinates $c$ of $l$ in the basis $l_1$, $l_2$, $l_3$.
2. Find the photo under the lamp $l$.

## What to submit

- $c$: $c_1$ in the top box, $c_2$ in the middle, $c_3$ in the bottom box. Type a fraction as it is, for example `7/3`.
- The photo: its four pixels, placed as in the photos above.
{% else %}
The three photos are linearly independent too, so they are a basis of all the photos your object can show.

## Task

Your three lamps, and the photos they gave:

$$
l_1 = {{ lamps[0] | tex }} \qquad l_2 = {{ lamps[1] | tex }} \qquad l_3 = {{ lamps[2] | tex }}
$$

$$
P_1 = {{ photos[0] | tex }} \qquad P_2 = {{ photos[1] | tex }} \qquad P_3 = {{ photos[2] | tex }}
$$

![Your three lamps over the table. The object is at the origin. Dashed lines lead from the lamps straight down to the table.](figure:your_lamps)

Somebody gives you a fourth photo of the object, taken by the same camera under a lamp that you do not know:

$$
P = {{ shot | tex }}
$$

1. Find the coordinates $c$ of $P$ in the basis $P_1$, $P_2$, $P_3$: the numbers with $P = c_1\,P_1 + c_2\,P_2 + c_3\,P_3$. Three of the four pixels are enough to find them; the fourth is a check.
2. Find the lamp $l$ that gave the photo $P$. For your object there is only one.

## What to submit

- $c$: $c_1$ in the top box, $c_2$ in the middle, $c_3$ in the bottom box. Type a fraction as it is, for example `7/3`.
- The lamp $l$: its $x$ in the top box, its $y$ in the middle, its $z$ in the bottom box.
{% endif %}
