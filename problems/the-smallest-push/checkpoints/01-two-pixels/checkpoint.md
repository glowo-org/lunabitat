---
title: Two pixels
kind: answer
fields: [slopes]
label_slopes: "The gradient of $z = {{ show.f }}$ at $a = {{ show.a }}$ and $b = {{ show.b }}$: the slope in $a$ in the top box, the slope in $b$ in the bottom box"
---
{% if show.stop -%}
Your photo shows a stop sign, and the network says so: the score is ${{ show.z0 }}$.
{%- else -%}
Your photo shows a sign, but not a stop sign, and the network says so: the score is ${{ show.z0 }}$.
{%- endif %} Start with only two of its pixels. All the others are **frozen**: they keep their greys. The greys of the two are called $a$ and $b$.

![Your photo, 32 pixels wide and 32 pixels high, and the two pixels that may change.](figure:your_photo)

With all the other greys fixed, the score depends on two numbers only. For this network it is

$$
z = {{ show.f }}
$$

How much does each of the two pixels matter? Ask them one at a time. Hold $b$ still, and change only $a$. Then the score depends on one number, and it has a slope at the grey of your photo, as in *Contrast Is a Slope*. This slope is called the **partial derivative** of $z$ with respect to $a$, and it is written $\frac{\partial z}{\partial a}$.

The other pixel has a slope of its own, $\frac{\partial z}{\partial b}$. There $a$ is held still, and only $b$ changes.

Put the two slopes together as an arrow, and you have the **gradient** of the score:

$$
\nabla z = \left( \frac{\partial z}{\partial a},\ \frac{\partial z}{\partial b} \right)
$$

## What to submit

The gradient of the score at the greys of your photo, $a = {{ show.a }}$ and $b = {{ show.b }}$: the slope in $a$ in the top box, the slope in $b$ in the bottom box. A slope is negative when the score falls while the pixel gets lighter.
