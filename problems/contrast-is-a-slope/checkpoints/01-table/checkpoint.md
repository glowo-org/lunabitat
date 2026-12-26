---
title: The curve as a table
kind: answer
fields: [slope, out, din]
label_slope: "The slope of the curve at the grey {{ v[2] }}, taken between the greys {{ v[1] }} and {{ v[3] }}"
label_out: "The difference on the screen between two greys near {{ v[2] }} that differ by {{ d }} in the photo"
label_din: "The difference in the photo between two greys near {{ v[2] }} that differ by {{ D }} on the screen"
---
An editor keeps a tone curve as a table. For every grey of the photo, from 0 (black) to 255 (white), the table holds the grey on the screen. These are five entries of yours, {{ s }} greys apart:

$$
\begin{array}{r|ccccc} \text{grey in the photo} & {{ v | join(' & ') }} \\ \hline \text{grey on the screen} & {{ T | join(' & ') }} \end{array}
$$

![The five entries of your table. On the dashed line, a curve would change nothing.](figure:your_table)

Your curve turns the grey {{ v[2] }} into {{ T[2] }}. Now go to a grey that is a little lighter than {{ v[2] }}. The screen gets lighter too, but not by the same amount. The **slope** of the curve says by how much: it is the change on the screen for each 1 that the grey in the photo goes up.

Take the slope at {{ v[2] }} from the two entries next to it, the ones for {{ v[1] }} and {{ v[3] }}. Between these two, treat the curve as a straight line.

## Two spots side by side

Two spots of the photo touch each other, and their greys are close to {{ v[2] }}, both between {{ v[1] }} and {{ v[3] }}. In the photo they differ by {{ d }}.

## What to submit

- The slope of the curve at {{ v[2] }}.
- How much the two spots differ on the screen.
- How much two greys near {{ v[2] }} must differ in the photo, so that they differ by {{ D }} on the screen.

Use the exact slope for all three, not a rounded one.
