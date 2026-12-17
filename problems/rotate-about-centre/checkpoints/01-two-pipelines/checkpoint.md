---
title: Two pipelines
kind: answer
fields: [M1, M2, k1, k2]
label_M1: "The matrix $M_1$ of pipeline 1 (first the {% if two.first == 'stretch' %}stretch $S$, then the rotation $R${% else %}rotation $R$, then the stretch $S${% endif %}), for $S = {{ two.S | tex }}$ and $R = {{ two.R | tex }}$: entry by entry as you would write it on paper"
label_M2: "The matrix $M_2$ of pipeline 2 (first the {% if two.first == 'stretch' %}rotation $R$, then the stretch $S${% else %}stretch $S$, then the rotation $R${% endif %}), for the same $S$ and $R$"
label_k1: "Where pipeline 1 puts the point $K = ({{ two.K | join(', ') }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
label_k2: "Where pipeline 2 puts the same point $K$"
---
Think of a photo going through a training pipeline. One step stretches it, the next one turns it, and each step is a matrix. *Points as Rows* gave you the tool that runs two steps as one, the product:

$$
(AB)\,x = A\,(Bx) \qquad \text{for every vector } x
$$

Read the right-hand side from the inside out: $B$ acts on $x$ first, then $A$ acts on what comes out. The one matrix $AB$ does the work of both steps. For example, if $B$ multiplies every $x$ coordinate by 5 and $A$ is a quarter turn counter-clockwise, the point $(1, 0)$ goes to $(5, 0)$, then to $(0, 5)$: that is $(AB)$ times $(1, 0)$.

The same page showed that $AB$ and $BA$ are usually different matrices. Here you see what that difference does to a picture.

## Two steps

Work on squared paper, with $x$ to the right and $y$ up.

The first step is a **stretch** along the axes. It {% if two.a == 1 %}keeps every $x$ coordinate and multiplies every $y$ coordinate by {{ two.b }}{% elif two.b == 1 %}multiplies every $x$ coordinate by {{ two.a }} and keeps every $y$ coordinate{% else %}multiplies every $x$ coordinate by {{ two.a }} and every $y$ coordinate by {{ two.b }}{% endif %}:

$$
S = {{ two.S | tex }}
$$

The second is a **rotation** about the origin, {% if two.kind == "quarter" %}a quarter turn{% else %}by about ${{ two.deg }}^\circ${% endif %}:

$$
R = {{ two.R | tex }}
$$

![Each step alone, on the unit square and the letter F (dashed: before the step). The blue and orange arrows are where $e_1$ and $e_2$ land: the columns of the matrix. Right: the keypoint $K$.](figure:two_steps)

As in *Rotation, Scale, Shear, Mirror*, the columns of a matrix are where it sends $e_1$ and $e_2$. You do not need to know which way $R$ turns: its matrix is enough.

## Two pipelines

Both pipelines use these two steps, in different orders.

{% if two.first == "stretch" -%}
- **Pipeline 1**: first the stretch $S$, then the rotation $R$.
- **Pipeline 2**: first the rotation $R$, then the stretch $S$.
{%- else -%}
- **Pipeline 1**: first the rotation $R$, then the stretch $S$.
- **Pipeline 2**: first the stretch $S$, then the rotation $R$.
{%- endif %}

## Task

1. Write the matrix $M_1$ of pipeline 1: the single matrix for which $M_1 x$ is where the pipeline puts the point $x$, for every $x$.
2. Write the matrix $M_2$ of pipeline 2 in the same way.
3. A keypoint is marked at $K = ({{ two.K | join(", ") }})$. Where does each pipeline put it?

## What to submit

- $M_1$ and $M_2$, each entry by entry as you would write it on paper: the form shows two rows of two boxes for each.
- The place where pipeline 1 puts $K$, and the place where pipeline 2 puts it: each with its $x$ coordinate in the top box and its $y$ coordinate in the bottom box.
