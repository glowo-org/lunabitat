---
title: "Transforms of the plane: the second step"
kind: answer
fields: [B]
label_B: "The matrix $B$ of {% if kind == 'turn' %}the turn about the origin by ${{ deg }}^\circ$ that you see go {{ sense }} on the screen{% elif kind == 'mirror' %}the mirror in the line through the origin at ${{ deg }}^\circ$ to the $x$ axis that you see run from the {{ runs }} on the screen{% elif axis == 'x' %}the shear along the $x$ axis that slides the point you see ${{ dist }}$ units above the origin on the screen by ${{ slide }}$ to the {{ toward }}{% else %}the shear along the $y$ axis that slides the point ${{ dist }}$ units to the right of the origin by ${{ slide }}$, {{ toward }} as you see it on the screen{% endif %}, in coordinates with $x$ to the right and $y$ down: entry by entry as you would write it on paper"
---
The second step of the pipeline, $B$, is a linear map of the plane too. It is told in words, as it acts on its own, on a patch that no other step has touched.

The pipeline works in the coordinates of a screen: $x$ points to the right and $y$ points **down**, the way rows of pixels are counted. Every direction in the description is as you see it when you look at the screen.

## The second step

{% if kind == "turn" -%}
$B$ turns the plane about the origin by ${{ deg }}^\circ$. The turn you see is **{{ sense }}**.
{%- elif kind == "mirror" -%}
$B$ mirrors the plane in a line through the origin. The line is at ${{ deg }}^\circ$ to the $x$ axis, and you see it run **from the {{ runs }}**.
{%- elif axis == "x" -%}
$B$ is a shear along the $x$ axis: every point of the $x$ axis stays where it is, and every other point slides parallel to that axis.

The point that you see ${{ dist }}$ units straight **above** the origin slides by ${{ slide }}$ {{ "unit" if slide == 1 else "units" }} to the **{{ toward }}**.
{%- else -%}
$B$ is a shear along the $y$ axis: every point of the $y$ axis stays where it is, and every other point slides parallel to that axis.

The point ${{ dist }}$ units to the **right** of the origin slides by ${{ slide }}$ {{ "unit" if slide == 1 else "units" }}, and you see it go **{{ toward }}**.
{%- endif %}

## What to submit

The matrix $B$ of this step: $Bx$ is where the step puts the point $x$, written as a column. Type it entry by entry as you would write it on paper: the form shows two rows of two boxes.
