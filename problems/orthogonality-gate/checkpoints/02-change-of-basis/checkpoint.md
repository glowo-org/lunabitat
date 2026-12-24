---
title: "Change of basis: a map given on the marker"
kind: answer
skills: [change-of-basis]
fields: [M, c2]
label_M: "The matrix $M$ for pixel offsets from the corner $o$ of the map that, in the coordinates of the marker with the edges $e_1 = {{ e1 | tex }}$ and $e_2 = {{ e2 | tex }}$, sends $(1, 0)$ to $({{ map.D[0][0] }}, {{ map.D[1][0] }})$ and $(0, 1)$ to $({{ map.D[0][1] }}, {{ map.D[1][1] }})$: entry by entry as you would write it on paper"
label_c2: "The coordinates of the vector $w = {{ k2.w_recipe }}$ in the basis $f_1 = {{ f1 | tex }}$, $f_2 = {{ f2 | tex }}$: the number in front of $f_1$ in the top box, the number in front of $f_2$ in the bottom box"
---
Your marker again, with its two edges as vectors of the image:

$$
e_1 = {{ e1 | tex }} \qquad e_2 = {{ e2 | tex }}
$$

## A map given on the marker

An app draws a picture over the marker and keeps it in marker coordinates. Now it changes the picture with a linear map of those coordinates. The corner $o$ stays where it is.

{% if map.kind == "turn" -%}
The map **turns** the picture a quarter turn about $o$: the marker point $(1, 0)$ goes to $({{ map.D[0][0] }}, {{ map.D[1][0] }})$, and $(0, 1)$ goes to $({{ map.D[0][1] }}, {{ map.D[1][1] }})$.
{%- elif map.kind == "mirror" -%}
The map **mirrors** the picture in the line of the {{ "first" if map.D[0][0] == 1 else "second" }} edge: the marker point $(1, 0)$ {% if map.D[0][0] == 1 %}stays where it is, and $(0, 1)$ goes to $(0, -1)${% else %}goes to $(-1, 0)$, and $(0, 1)$ stays where it is{% endif %}.
{%- elif map.kind == "swap" -%}
The map makes the two edges **change places**: the marker point $(1, 0)$ goes to $(0, 1)$, and $(0, 1)$ goes to $(1, 0)$.
{%- else -%}
The map **stretches** the picture along the edges: the marker point $(1, 0)$ {% if map.D[0][0] == 1 %}stays where it is{% else %}goes to $({{ map.D[0][0] }}, 0)${% endif %}, and $(0, 1)$ {% if map.D[1][1] == 1 %}stays where it is{% else %}goes to $(0, {{ map.D[1][1] }})${% endif %}.
{%- endif %}

The program that draws works in pixels. It writes a point as $o + d$, where $d$ is the **offset** from the corner, and it needs the same map as a matrix $M$ for offsets: the map sends the point with the offset $d$ to the point with the offset $M d$.

## A second marker

A second marker lies in the same image. Its two edges are

$$
f_1 = {{ f1 | tex }} \qquad f_2 = {{ f2 | tex }}
$$

![Left: your marker. Right: the second marker. Each small square is a pixel.](figure:two_markers)

A vector $w$ of the image is measured with the edges of your marker:

$$
w = {{ k2.w_recipe }}
$$

## What to submit

- $M$, entry by entry as you would write it on paper.
- The coordinates of $w$ in the basis $f_1$, $f_2$: the two numbers $c'_1$ and $c'_2$ with $w = c'_1\,f_1 + c'_2\,f_2$. Put $c'_1$ in the top box and $c'_2$ in the bottom box.
