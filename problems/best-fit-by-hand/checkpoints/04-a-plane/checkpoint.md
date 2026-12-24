---
title: A plane through more samples than it needs
kind: answer
fields: [plane, d]
label_plane: "The least-squares plane $d = u\,x + v\,y + h$ through your {{ count_word }} samples: $u$ in the top box, $v$ in the middle, $h$ in the bottom"
label_d: "The disparity that this plane gives the pixel $Q = ({{ Q | join(', ') }})$"
---
A stereo camera on a car looks at the road. Its two lenses see each point of the scene at slightly different places, and the shift between them, in pixels, is the **disparity** $d$ of that pixel. Over a flat road it follows a plane, as in *None, One or a Line of Them*:

$$
d = u\,x + v\,y + h
$$

Three samples that are not on one line fix such a plane exactly. But a real matcher returns many more, each with a little noise, and no plane passes through all of them. Here are your {{ count_word }}:

{% for q in pix -%}
- the pixel $({{ q[0] }}, {{ q[1] }})$ has disparity ${{ dis[loop.index0] }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Your {{ count_word }} samples in the image, $y$ down. The number next to each sample is its disparity. At the pixel $Q$ the matcher found nothing.](figure:disparity_samples)

The method is the same, with one more column. In the order $(u, v, h)$ of the unknowns, row $i$ of $A$ is $(x_i, y_i, 1)$, and $b$ holds the disparities. Now $A^\top A\,w = A^\top b$ is three equations for three unknowns.

## What to submit

- The least-squares plane through your samples: $u$ in the top box, $v$ in the middle, $h$ in the bottom.
- The disparity that this plane gives the pixel $Q = ({{ Q | join(', ') }})$: one number.

## Note

Look at the third equation first, the one from the column of ones. Use it to remove $h$ from the other two, and your numbers stay small.
