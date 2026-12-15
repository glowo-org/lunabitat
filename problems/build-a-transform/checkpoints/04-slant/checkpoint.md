---
title: A slant
kind: answer
fields: [S, q]
label_S: "The matrix $S$ of the shear along the ${{ slant.axis }}$ axis that sets the {% if slant.axis == 'x' %}stroke from $(0, 0)$ to $({{ slant.tip | join(', ') }})$ upright, with its end on the $y$ axis{% else %}baseline from $(0, 0)$ to $({{ slant.tip | join(', ') }})$ level, with its end on the $x$ axis{% endif %} ($x$ to the right, $y$ {{ slant.y }}): entry by entry as you would write it by hand"
label_q: "Where the point $({{ slant.point | join(', ') }})$ lands under that shear: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
A turn and a mirror move the sheet, and a scaling makes it bigger or smaller: a square stays a square. A **shear** pushes the sheet out of shape, the way a pack of cards leans when you push its top card sideways. Italic letters are upright letters after a shear, and handwriting is straightened by a shear before it is recognised.

{% if slant.axis == "x" -%}
A shear **along the $x$ axis** leaves every point of the $x$ axis where it is. Every other point moves parallel to that axis and keeps its $y$. A point with the coordinate $y$ slides by $k\,y$ along $x$. The number $k$ is the **shear factor**, the same for the whole plane. Where $k\,y$ is negative, the point slides towards negative $x$.
{%- else -%}
A shear **along the $y$ axis** leaves every point of the $y$ axis where it is. Every other point moves parallel to that axis and keeps its $x$. A point with the coordinate $x$ slides by $k\,x$ along $y$. The number $k$ is the **shear factor**, the same for the whole plane. Where $k\,x$ is negative, the point slides towards negative $y$.
{%- endif %}

![A pack of three cards on squared paper, sheared along ${{ slant.axis }}$ with the factor $k = 1$: each card slides by $k$ times its distance from the ${{ slant.axis }}$ axis (green arrows). The points on the axis, along the {% if slant.axis == 'x' %}bottom{% else %}left{% endif %} edge, do not move.](figure:shear_cards)

## Your shear

{% if slant.frame == "paper" -%}
A page of handwriting lies on squared paper, with $x$ to the right and $y$ **up**.
{%- else -%}
A page of handwriting has been scanned. Its pixel coordinates have $x$ to the right and $y$ **down**.
{%- endif %}

{% if slant.axis == "x" -%}
One slanted stroke of a letter runs from the origin to the point $T = ({{ slant.tip | join(", ") }})$. To straighten the writing, the page is sheared along the $x$ axis so that this stroke comes out **upright**: its end $T$ has to land on the $y$ axis.
{%- else -%}
The upright strokes of the writing stand straight, but the line of writing is not level: its baseline goes from the origin to the point $T = ({{ slant.tip | join(", ") }})$. To straighten it, the page is sheared along the $y$ axis so that the baseline comes out **level**: its end $T$ has to land on the $x$ axis.
{%- endif %}

![Your {% if slant.frame == "paper" %}paper{% else %}scan{% endif %}, with $y$ {{ slant.y }}: the {% if slant.axis == "x" %}slanted stroke{% else %}sloping baseline, with upright strokes standing on it,{% endif %} from the origin to $T$, and the point $Q$.](figure:your_stroke)

## Task

1. Write the matrix $S$ of this shear: the matrix for which $Sx$ is the landing point of $x$, for every $x$.
2. The shear moves the whole page. Where does the point $Q = ({{ slant.point | join(", ") }})$ land?

## What to submit

- $S$, entry by entry as you would write it by hand: the form shows two rows of two boxes.
- The landing point of $Q$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

Every entry is a whole number or a fraction.

## Note

Find the factor first. How far does $T$ have to slide, and which of its coordinates decides how far it slides? Then ask where $e_1$ and $e_2$ go.
