---
title: Two camera conventions
kind: answer
fields: [R2, t2]
label_R2: "The rotation $R'$ of the same motion in the axes of {{ dst_name }} ($x$ {{ dst_axes[0] }}, $y$ {{ dst_axes[1] }}, $z$ {{ dst_axes[2] }}), for $R = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ in the axes of {{ src_name }} ($x$ {{ src_axes[0] }}, $y$ {{ src_axes[1] }}, $z$ {{ src_axes[2] }}): entry by entry as you would write it on paper, a fraction as 2/{{ pose.den }}"
label_t2: "The translation $t'$ of the same motion in the axes of {{ dst_name }}, for $t = ({{ pose.t | join(', ') }})$ in the axes of {{ src_name }}: its three entries from top to bottom"
---
Programs that work with cameras fix three axes to the camera, and they do not agree on how. So when one program hands a motion to another, the numbers of the motion have to be rewritten.

## Your conventions

A tracker follows a camera through a video. It uses the axes of **{{ src_name }}**: $x$ points {{ src_axes[0] }}, $y$ points {{ src_axes[1] }} and $z$ points {{ src_axes[2] }}. Your program uses the axes of **{{ dst_name }}**: $x$ points {{ dst_axes[0] }}, $y$ points {{ dst_axes[1] }} and $z$ points {{ dst_axes[2] }}. (ROS is the software that many robots run on.)

![The same camera with the axes of the tracker (left) and of your program (right). The camera is at the tip of the pyramid and looks towards its base. The small triangle marks the top of the image.](figure:your_conventions)

Between two frames the camera moves, and the tracker reports the motion as a rotation $R$ and a translation $t$:

$$
R = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad t = {{ pose.t | tex }}
$$

A point of the scene with the coordinates $X$ in the axes of the camera at the first frame has the coordinates $RX + t$ in the axes of the camera at the second frame. Both are written in the axes of {{ src_name }}.

In the axes of {{ dst_name }} the same point has other coordinates, $X'$. The motion stays the same, and you need the rotation $R'$ and the translation $t'$ that describe it there: if $X'$ are the new coordinates of a point at the first frame, then $R'X' + t'$ must be its new coordinates at the second frame.

## Task

1. Write the rotation $R'$ of the same motion in the axes of {{ dst_name }}.
2. Write its translation $t'$.

## What to submit

- $R'$, entry by entry as you would write it on paper: three rows of three boxes. Type a fraction as `2/{{ pose.den }}`.
- $t'$: its three entries from top to bottom.

Both must be exact.

## Note

First write down the matrix $S$ that turns the coordinates of {{ src_name }} into those of {{ dst_name }}, $X' = SX$, and test it on a point that you can picture, such as a point straight in front of the camera. $S$ only moves entries and changes signs, so there is little to compute. The motion is known only in the axes of {{ src_name }}, so the way is the one of checkpoint 2. Take care which matrix stands on which side.
