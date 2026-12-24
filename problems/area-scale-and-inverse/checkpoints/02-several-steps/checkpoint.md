---
title: Several steps
kind: answer
fields: [det, area]
label_det: "The determinant of $M = {{ chain.product }}$, the matrix of the whole pipeline"
label_area: "The area of the ellipse that $M$ makes of a disc of radius ${{ chain.r }}$: an area as a ruler measures it, without a sign"
---
An augmentation pipeline turns a photo, flips it, zooms into it and slants it. Each step is a matrix. Does the whole pipeline enlarge the picture, and does it mirror it? You can tell without multiplying the matrices.

Let two maps act one after the other: first $B$, then $A$. $B$ multiplies every signed area by $\det B$. Then $A$ multiplies what it gets by $\det A$. Together:

$$
\det(AB) = \det A \cdot \det B
$$

The same holds for three factors, or for five.

## Your pipeline

The picture lies on squared paper, with $x$ to the right and $y$ up, and its centre is at the origin. The pipeline has {{ chain.steps | length }} steps, which act in this order:

{% for s in chain.steps -%}
{{ loop.index }}. {{ s.text }}
{% endfor %}

![Each step on its own, in the order in which they act: the letter F before the step (dashed) and after it (purple).](figure:pipeline)

The last step stands on the left, so the matrix of the whole pipeline is

$$
M = {{ chain.product }}
$$

Before the pipeline, there is a round blob in the picture: a disc of radius ${{ chain.r }}$. The pipeline turns it into an ellipse.

## What to submit

- $\det M$, with its sign.
- The area of the ellipse. It has no sign: it is what you would measure on the paper. It is a multiple of $\pi$.

<!-- hints -->
Each step alone: what does it do to the unit square?

<!-- hint -->
The ellipse: do you need its axes at all?
<!-- /hints -->
