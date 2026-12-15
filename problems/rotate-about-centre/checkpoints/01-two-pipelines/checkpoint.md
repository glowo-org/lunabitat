---
title: Two pipelines
kind: answer
fields: [M1, M2, k1, k2]
label_M1: "The matrix $M_1$ of pipeline 1 (first the {% if two.first == 'stretch' %}stretch $S$, then the rotation $R${% else %}rotation $R$, then the stretch $S${% endif %}), for $S = {{ two.S | tex }}$ and $R = {{ two.R | tex }}$: entry by entry as you would write it on paper"
label_M2: "The matrix $M_2$ of pipeline 2 (first the {% if two.first == 'stretch' %}rotation $R$, then the stretch $S${% else %}stretch $S$, then the rotation $R${% endif %}), for the same $S$ and $R$"
label_k1: "Where pipeline 1 puts the point $K = ({{ two.K | join(', ') }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
label_k2: "Where pipeline 2 puts the same point $K$"
---
A training pipeline rarely does one thing to a photo. It stretches it, turns it, flips it, one step after the other, and each step is a matrix. *Points as Rows* gave the tool that runs several steps as one, the product of two matrices. For two matrices $A$ and $B$ with two rows and two columns,

$$
(AB)\,x = A\,(Bx) \qquad \text{for every vector } x
$$

so the one matrix $AB$ does the work of two steps. The same page showed, on one example, that $AB$ and $BA$ are different matrices as a rule. This checkpoint looks at what that difference does to a picture.

## Two steps

A **stretch** along the axes, which {% if two.a == 1 %}leaves every $x$ coordinate as it is and multiplies every $y$ coordinate by {{ two.b }}{% elif two.b == 1 %}multiplies every $x$ coordinate by {{ two.a }} and leaves every $y$ coordinate as it is{% else %}multiplies every $x$ coordinate by {{ two.a }} and every $y$ coordinate by {{ two.b }}{% endif %}:

$$
S = {{ two.S | tex }}
$$

And a **rotation** about the origin, {% if two.kind == "quarter" %}a quarter turn{% else %}by an angle of about ${{ two.deg }}^\circ${% endif %}:

$$
R = {{ two.R | tex }}
$$

Its columns are the places where it sends $e_1$ and $e_2$, as in *Rotation, Scale, Shear, Mirror*. The matrix is all you need of it: which way it turns plays no part here.

Two pipelines are built from these two steps.

{% if two.first == "stretch" -%}
- **Pipeline 1**: first the stretch $S$, then the rotation $R$.
- **Pipeline 2**: first the rotation $R$, then the stretch $S$.
{%- else -%}
- **Pipeline 1**: first the rotation $R$, then the stretch $S$.
- **Pipeline 2**: first the stretch $S$, then the rotation $R$.
{%- endif %}

## Task

1. Write the matrix $M_1$ of pipeline 1: the single matrix for which $M_1 x$ is where the pipeline puts the point $x$, whatever $x$ is.
2. Write the matrix $M_2$ of pipeline 2 in the same way.
3. A keypoint is labelled at $K = ({{ two.K | join(", ") }})$. Where does each pipeline put it?

## What to submit

- $M_1$ and $M_2$, each entry by entry as you would write it on paper: the form shows two rows of two boxes for each.
- The place where pipeline 1 puts $K$, and the place where pipeline 2 puts it: each with its $x$ coordinate in the top box and its $y$ coordinate in the bottom box.
