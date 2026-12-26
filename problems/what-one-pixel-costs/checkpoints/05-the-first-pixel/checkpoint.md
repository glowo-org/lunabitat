---
title: What the first pixel costs
kind: answer
fields: [w1]
label_w1: "The width $w$ of the box whose IoU falls by ${{ show.c }}$ points per pixel at the start of a slide to the side"
---
Take another box. You do not know its width $w$. At the start it fits: the object has the same size and lies in the same place. Then the object slides to one side only, not up or down.

![The box (blue) and the object (orange) after a slide of $x$ pixels. The figure is not to scale.](figure:another_box)

The IoU is in points again, from 0 to 100. $I$ is the area that the two share, and $U$ is all that they cover together:

$$
\text{IoU} = 100 \cdot \frac{I}{U}
$$

How much does the very first pixel cost? That is a slope once more, but this time per pixel of the slide, not per frame. It is taken at the start, at $x = 0$: what is lost over one whole pixel is a little different.

For this box, the IoU falls by ${{ show.c }}$ points per pixel at the start.

## What to submit

The width $w$ of the box, in pixels. Its height does not matter.

<!-- hints -->
A letter for the height, then $I$ and $U$?

<!-- hint -->
Top and bottom both change: what does each cost at $x = 0$?
<!-- /hints -->
