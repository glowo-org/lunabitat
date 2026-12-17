---
title: "Transforms of the plane: the second step"
kind: answer
skills: [transforms-2d]
fields: [B]
label_B: "The matrix $B$ of {% if kind == 'turn' %}the turn about the origin by ${{ deg }}^\circ$ that you see go {{ sense }} on the screen{% elif kind == 'mirror' %}the mirror in the line through the origin at ${{ deg }}^\circ$ to the $x$ axis that you see run from the {{ runs }} on the screen{% elif axis == 'x' %}the shear along the $x$ axis that slides the point you see ${{ dist }}$ units above the origin on the screen by ${{ slide }}$ to the {{ toward }}{% else %}the shear along the $y$ axis that slides the point ${{ dist }}$ units to the right of the origin by ${{ slide }}$, {{ toward }} as you see it on the screen{% endif %}, in coordinates with $x$ to the right and $y$ down: entry by entry as you would write it on paper"
---
The second step of the pipeline, $B$, is a linear map of the plane too. This time you get it in words. The words describe this step alone, acting on the original patch.

The pipeline works in the coordinates of a screen: $x$ points to the right and $y$ points **down**, the way rows of pixels are counted. Every direction in the words is what you see when you look at the screen.

## The second step

{% if kind == "turn" -%}
$B$ turns the plane about the origin by ${{ deg }}^\circ$. You see the turn go **{{ sense }}**.

![Your screen, with $y$ down. The gray arrow shows which way the turn goes, not how far.](figure:the_step)
{%- elif kind == "mirror" -%}
$B$ mirrors the plane in a line through the origin. The line is at ${{ deg }}^\circ$ to the $x$ axis, and you see it run **from the {{ runs }}**.

![Your screen, with $y$ down, and the mirror line.](figure:the_step)
{%- elif axis == "x" -%}
$B$ is a shear along the $x$ axis: the points of the $x$ axis stay where they are, and every other point slides parallel to that axis.

The point that you see ${{ dist }}$ units straight **above** the origin slides by ${{ slide }}$ {{ "unit" if slide == 1 else "units" }} to the **{{ toward }}**.

![Your screen, with $y$ down. The $x$ axis, drawn thick, stays where it is. The green point, ${{ dist }}$ above the origin, slides ${{ slide }}$ to the {{ toward }}.](figure:the_step)
{%- else -%}
$B$ is a shear along the $y$ axis: the points of the $y$ axis stay where they are, and every other point slides parallel to that axis.

The point ${{ dist }}$ units to the **right** of the origin slides by ${{ slide }}$ {{ "unit" if slide == 1 else "units" }}, and you see it go **{{ toward }}**.

![Your screen, with $y$ down. The $y$ axis, drawn thick, stays where it is. The green point, ${{ dist }}$ to the right of the origin, slides ${{ slide }}$ {{ toward }}.](figure:the_step)
{%- endif %}

## What to submit

The matrix $B$ of this step: $Bx$ is where the step puts the point $x$, written as a column. Type it entry by entry as you would write it on paper: the form shows two rows of two boxes.
