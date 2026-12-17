---
title: "Matrix product: both steps as one"
kind: answer
skills: [matrix-product]
fields: [M]
label_M: "The single matrix $M$ that does the work of {% if stated == 'words' %}the pipeline that applies first $A$, then $B${% elif stated == 'lines' %}the two lines `mid = A @ x` and `out = B @ mid`, so that `out = M @ x`{% else %}the line `out = B @ (A @ x)`, so that `out = M @ x`{% endif %}, for $A = {{ A | tex }}$ and $B = {{ B | tex }}$: entry by entry as you would write it on paper"
---
The two steps of the pipeline, as matrices:

$$
A = {{ A | tex }} \qquad B = {{ B | tex }}
$$

![Each step on your screen, with $y$ down, drawn by where it sends $e_1 = (1, 0)$ (blue) and $e_2 = (0, 1)$ (orange). These two arrows are the columns of its matrix.](figure:two_steps)

A point is a column, and a matrix stands to the left of the point it moves.

{% if stated == "words" -%}
The pipeline applies **first $A$, then $B$**: every point of the patch goes through $A$, and what comes out goes through $B$.
{%- elif stated == "lines" -%}
The code of the pipeline moves a point `x`, a column of two numbers, in two lines:

```python
mid = A @ x
out = B @ mid
```

`@` is numpy's product of a matrix with a vector, and of two matrices.
{%- else -%}
The code of the pipeline moves a point `x`, a column of two numbers, in one line:

```python
out = B @ (A @ x)
```

`@` is numpy's product of a matrix with a vector, and of two matrices.
{%- endif %}

## What to submit

The single matrix $M$ that does the whole pipeline in one go: {% if stated == "words" %}$Mx$ is where the pipeline puts the point $x$, whatever $x$ is{% else %}`M @ x` gives the `out` of the code, whatever the point `x` is{% endif %}. Type it entry by entry as you would write it on paper: the form shows two rows of two boxes.
