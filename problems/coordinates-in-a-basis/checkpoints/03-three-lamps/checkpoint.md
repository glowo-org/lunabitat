---
title: Three lamps
kind: answer
fields: [c, out]
label_c: "{% if light == 'forward' %}The coordinates $c$ of the lamp $l = {{ target | tex }}$ in the basis $l_1 = {{ lamps[0] | tex }}$, $l_2 = {{ lamps[1] | tex }}$, $l_3 = {{ lamps[2] | tex }}${% else %}The coordinates $c$ of the photo $P = {{ shot | tex }}$ in the basis $P_1 = {{ photos[0] | tex }}$, $P_2 = {{ photos[1] | tex }}$, $P_3 = {{ photos[2] | tex }}$, so that $P = c_1 P_1 + c_2 P_2 + c_3 P_3${% endif %}: $c_1$ in the top box, $c_2$ in the middle, $c_3$ in the bottom box"
label_out: "{% if light == 'forward' %}The photo under the lamp $l$, for the photos $P_1 = {{ photos[0] | tex }}$, $P_2 = {{ photos[1] | tex }}$, $P_3 = {{ photos[2] | tex }}$ of the lamps $l_1$, $l_2$, $l_3$: its four pixels, placed as in the photos{% else %}The lamp $l$ that gave the photo $P$, for the lamps $l_1 = {{ lamps[0] | tex }}$, $l_2 = {{ lamps[1] | tex }}$, $l_3 = {{ lamps[2] | tex }}$ of the photos $P_1$, $P_2$, $P_3$: its $x$ in the top box, its $y$ in the middle, its $z$ in the bottom box{% endif %}"
---
A matte object lies on a table: a pebble, a figure of clay. A camera above it does not move. You switch on a lamp and take a photo. You move the lamp and take another one. Later you want a photo under a lamp that you never switched on.

*Image-based relighting* makes that photo from the ones you have. It does not need to know the shape of the object. It needs a basis.

## A lamp is a vector

Describe a lamp by a vector $l$ with three entries. It points from the object towards the lamp, and its length is the strength of the lamp. The $x$ and $y$ axes lie on the table, and $z$ points up. A lamp that is twice as strong in the same place is $2\,l$.

## A matte surface adds its lamps

Look at one pixel. It sees a small patch of the object. How bright the patch looks depends on its paint, and on how the patch is turned towards the lamp. For a matte surface the rule is simple. The patch has a vector $m$ of its own: it points straight out of the surface, and its length is the brightness of the paint. Then

$$
\text{brightness of the pixel} = m \cdot l
$$

You never get to know $m$. Only the form of the rule matters: it is a dot product with $l$. So when you scale the lamp, the pixel scales with it, and when you add two lamp vectors, the pixel adds the two brightnesses. That holds for every pixel, so it holds for the whole photo:

$$
\text{the photo under } c_1\,l_1 + c_2\,l_2 + c_3\,l_3 \quad \text{is} \quad c_1\,P_1 + c_2\,P_2 + c_3\,P_3
$$

Here $P_1$, $P_2$ and $P_3$ are the photos under the lamps $l_1$, $l_2$ and $l_3$. Photos are scaled and added pixel by pixel, as vectors are entry by entry. In this checkpoint a photo has only four pixels, two rows of two, so a photo is a vector with four entries that is written as a square.

![An example with two lamps. The photo under the lamp $2\,l_1 - l_2$ is $2\,P_1 - P_2$, pixel by pixel: the top left pixel is $2 \cdot 2 - 1 = 3$.](figure:example_relight)

Look at the minus sign in the example. No lamp has negative strength. But a photo can be subtracted, and the result is a real photo: the photo under the lamp $2\,l_1 - l_2$.

The rule has limits. A patch that is turned away from the lamp is in shadow: its brightness is 0, not negative. And a shiny surface does not follow the rule at all. In this checkpoint every lamp lights every pixel, and no surface is shiny.

<!-- page -->

## Three lamps are a basis of space

So the photo under a new lamp is known as soon as the lamp is a combination of your lamps. Which lamps are? If your three lamp vectors are a **basis of space**, all of them.

Three vectors of space are a basis when they are linearly independent: no loop, so none of them lies in the plane of the other two. Then every vector $l$ of space has exactly one recipe:

$$
c_1\,l_1 + c_2\,l_2 + c_3\,l_3 = l \qquad \text{or} \qquad Lc = l
$$

The matrix $L$ has the three lamps as its columns. This is a system of three equations with three unknowns, and you solve it by elimination, as in *Three Matches, One Affine Map*.
{% if light == 'forward' %}
## Task

Your three lamps:

$$
l_1 = {{ lamps[0] | tex }} \qquad l_2 = {{ lamps[1] | tex }} \qquad l_3 = {{ lamps[2] | tex }}
$$

![Your three lamps over the table, and the fourth lamp $l$. The object is at the origin. Dashed lines lead from the lamps straight down to the table.](figure:your_lamps)

The photos they gave:

$$
P_1 = {{ photos[0] | tex }} \qquad P_2 = {{ photos[1] | tex }} \qquad P_3 = {{ photos[2] | tex }}
$$

![Your three photos. A larger number is a brighter pixel.](figure:your_photos)

Now a fourth lamp:

$$
l = {{ target | tex }}
$$

1. Find the coordinates $c$ of $l$ in the basis $l_1$, $l_2$, $l_3$.
2. Find the photo under the lamp $l$.

## What to submit

- $c$: $c_1$ in the top box, $c_2$ in the middle, $c_3$ in the bottom box. Type a fraction as it is, for example `7/3`.
- The photo: its four pixels, placed as in the photos above.
{% else %}
## The other way round

The same coordinates also lead back from a photo to its lamp. Somebody gives you a fourth photo $P$ of the object, taken by the same camera under a lamp that you do not know. Suppose you find numbers with

$$
P = c_1\,P_1 + c_2\,P_2 + c_3\,P_3
$$

Then the lamp $c_1\,l_1 + c_2\,l_2 + c_3\,l_3$ gives exactly this photo. For your object no other lamp does, so that is the lamp.

The three photos are linearly independent, as the three lamps are. So they are a basis too: a basis of all the photos your object can show. The numbers $c$ are the coordinates of $P$ in that basis.

To find $c$, look at one pixel at a time. Each pixel gives one equation: $c_1$ times its value in $P_1$, plus $c_2$ times its value in $P_2$, plus $c_3$ times its value in $P_3$, is its value in $P$. Four pixels give four equations for three unknowns. A photo of a real lamp satisfies all four. So solve three of them, and use the fourth as a check.

## Task

Your three lamps:

$$
l_1 = {{ lamps[0] | tex }} \qquad l_2 = {{ lamps[1] | tex }} \qquad l_3 = {{ lamps[2] | tex }}
$$

![Your three lamps over the table. The object is at the origin. Dashed lines lead from the lamps straight down to the table.](figure:your_lamps)

The photos they gave, and the fourth photo:

$$
P_1 = {{ photos[0] | tex }} \qquad P_2 = {{ photos[1] | tex }} \qquad P_3 = {{ photos[2] | tex }} \qquad P = {{ shot | tex }}
$$

![Your three photos, and the fourth photo $P$. A larger number is a brighter pixel.](figure:your_photos)

1. Find the coordinates $c$ of $P$ in the basis $P_1$, $P_2$, $P_3$: the numbers with $P = c_1\,P_1 + c_2\,P_2 + c_3\,P_3$.
2. Find the lamp $l$ that gave the photo $P$.

## What to submit

- $c$: $c_1$ in the top box, $c_2$ in the middle, $c_3$ in the bottom box. Type a fraction as it is, for example `7/3`.
- The lamp $l$: its $x$ in the top box, its $y$ in the middle, its $z$ in the bottom box.
{% endif %}
