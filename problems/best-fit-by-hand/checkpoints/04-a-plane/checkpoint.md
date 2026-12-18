---
title: A plane through more samples than it needs
kind: answer
fields: [plane, d]
label_plane: "The least-squares plane $d = u\,x + v\,y + h$ through your {{ count_word }} samples: $u$ in the top box, $v$ in the middle, $h$ in the bottom"
label_d: "The disparity that this plane gives the pixel $Q = ({{ Q | join(', ') }})$"
---
## More samples than a plane needs

A stereo camera on a car looks at the road. Its two lenses see each point of the scene at slightly different places, and the shift between them, in pixels, is the **disparity** of that pixel. Near things shift a lot, far things hardly at all.

*None, One or a Line of Them* showed how such a camera sees a flat surface. Over a plane, the disparity $d$ of the pixel $(x, y)$ is

$$
d = u\,x + v\,y + h
$$

Here $u$ is how much the disparity grows from one pixel to the next one on its right, $v$ how much it grows from one pixel to the next one below, and $h$ is the disparity at the pixel $(0, 0)$.

In that problem, three samples on one line of the image were too few to fix the plane. Three samples that are not on one line fix it exactly. But a real matcher returns many more than three, each with a little noise, and then no plane passes through all of them. Here are {{ count_word }} samples from the road:

{% for q in pix -%}
- the pixel $({{ q[0] }}, {{ q[1] }})$ has disparity ${{ dis[loop.index0] }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Your {{ count_word }} samples in the image, $y$ down. The number next to each sample is its disparity. At the pixel $Q$ the matcher found nothing.](figure:disparity_samples)

## The same method, with one more column

Each sample is one equation, $u\,x_i + v\,y_i + h = d_i$. So $A$ has one row for each sample and one column for each unknown, in the order $(u, v, h)$: row $i$ is $(x_i, y_i, 1)$. The vector $b$ holds the disparities. The best plane solves the normal equations

$$
A^\top A \begin{bmatrix} u \\ v \\ h \end{bmatrix} = A^\top b
$$

and these are now three equations for three unknowns. The entries of $A^\top A$ are again dot products of two columns: the sum of the $x_i^2$, the sum of the $x_i y_i$, the sum of the $x_i$, and so on.

**A tip before you eliminate.** You may solve the three equations in any order. Look at the third one first. It comes from the column of ones, and it has the smallest numbers. If you use it to remove $h$ from the other two equations, your numbers stay small. The pages after this checkpoint show what that step means.

## Task

1. Build the normal equations for your {{ count_word }} samples and solve them. The solution $(u, v, h)$ is the plane with the smallest sum of squared leftovers $d_i - (u\,x_i + v\,y_i + h)$.
2. At the pixel $Q = ({{ Q | join(', ') }})$ the matcher found no disparity. Give the disparity that your plane has there.

## What to submit

- The plane: $u$ in the top box, $v$ in the middle, $h$ in the bottom.
- The disparity at $Q$: one number.

The checkpoint passes when both are right.
