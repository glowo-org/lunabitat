---
title: The best push
kind: answer
fields: [push]
label_push: "The slopes are ${{ show.ga }}$ in $a$ and ${{ show.gb }}$ in $b$. The push of length ${{ show.L }}$ that, by the slopes, {% if show.stop %}lowers{% else %}raises{% endif %} the score most: $\Delta a$ in the top box, $\Delta b$ in the bottom box"
---
{% if show.stop -%}
Now somebody wants to fool the network, so that it no longer says "stop sign". The score has to fall.
{%- else -%}
Now somebody wants to fool the network, so that it says "stop sign". The score has to rise.
{%- endif %} Both pixels may change: $a$ by $\Delta a$, and $b$ by $\Delta b$. A positive change makes a pixel lighter, a negative one makes it darker. The two changes together are an arrow, $(\Delta a, \Delta b)$. We call it a **push**.

How large is a push? Take the length of the arrow:

$$
\sqrt{(\Delta a)^2 + (\Delta b)^2}
$$

Your push must have the length ${{ show.L }}$. You can use all of it on one pixel, or change both pixels, each by less than ${{ show.L }}$.

![Every push of length ${{ show.L }}$ starts at your photo, the black point, and ends on this circle. At the four marked points, only one pixel changes.](figure:one_length)

The slopes are still ${{ show.ga }}$ in $a$ and ${{ show.gb }}$ in $b$. Which of all these pushes {% if show.stop %}lowers{% else %}raises{% endif %} the score most, by the slopes, as if they stayed the same while the greys change?

## What to submit

This push: $\Delta a$ in the top box and $\Delta b$ in the bottom box, each with its sign. You can type a calculation instead of its result.

<!-- hints -->
The angle between your push and the gradient?

<!-- hint -->
What does this angle do to their [dot product](concept:dot-product)?
<!-- /hints -->
