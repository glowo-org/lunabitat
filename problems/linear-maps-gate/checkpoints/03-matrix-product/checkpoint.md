---
title: "Matrix product: both steps as one"
kind: answer
skills: [matrix-multiplication]
fields: [M]
label_M: "The single matrix $M$ that does the work of {% if stated == 'words' %}the pipeline that applies first $A$, then $B${% elif stated == 'lines' %}the two lines `mid = A @ x` and `out = B @ mid`, so that `out = M @ x`{% else %}the line `out = B @ (A @ x)`, so that `out = M @ x`{% endif %}, for $A = {{ A | tex }}$ and $B = {{ B | tex }}$: entry by entry as you would write it on paper"
---
The two steps of the pipeline, as matrices:

$$
A = {{ A | tex }} \qquad B = {{ B | tex }}
$$

![Your screen, with $y$ down: where each step sends $e_1 = (1, 0)$ (blue) and $e_2 = (0, 1)$ (orange).](figure:two_steps)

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

The single matrix $M$ that does the whole pipeline in one go, entry by entry as you would write it on paper: {% if stated == "words" %}$Mx$ is where the pipeline puts the point $x$, written as a column, whatever $x$ is{% else %}`M @ x` gives the `out` of the code, whatever the point `x` is{% endif %}.
