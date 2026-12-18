---
title: Two camera conventions
kind: answer
fields: [R2, t2]
label_R2: "The rotation $R'$ of the same motion in the axes of {{ dst_name }} ($x$ {{ dst_axes[0] }}, $y$ {{ dst_axes[1] }}, $z$ {{ dst_axes[2] }}), for $R = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ in the axes of {{ src_name }} ($x$ {{ src_axes[0] }}, $y$ {{ src_axes[1] }}, $z$ {{ src_axes[2] }}): entry by entry as you would write it on paper, a fraction as 2/{{ pose.den }}"
label_t2: "The translation $t'$ of the same motion in the axes of {{ dst_name }}, for $t = ({{ pose.t | join(', ') }})$ in the axes of {{ src_name }}: its three entries from top to bottom"
---
## Which way does $y$ point?

Every program that works with cameras fixes three axes to the camera. They do not agree on how:

- **OpenCV**: $x$ points right, $y$ points down and $z$ points forward, the way the camera looks. That matches the pixels of an image, where $y$ grows downwards.
- **OpenGL**, and Blender with it: $x$ points right, $y$ points up and $z$ points backward. The camera looks along $-z$.
- **ROS**, for the body of a robot: $x$ points forward, $y$ points left and $z$ points up.

![One camera, with the axes of OpenCV and of OpenGL. The pyramid is what the camera sees: the camera is at its tip and looks towards its base. The small triangle marks the top of the image.](figure:example_conventions)

Each convention is a basis of the same space. Take a point that is 2 metres to the right of the camera, 1 metre above it and 5 metres in front of it. It is one point. In OpenCV its coordinates are $(2, -1, 5)$, and in OpenGL they are $(2, 1, -5)$.

Going from one convention to the other is a change of basis, so it is a matrix. From OpenCV to OpenGL the second and third coordinates change their signs:

$$
X' = S X \qquad S = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}
$$

Here $X$ holds the coordinates of a point in the old axes and $X'$ the coordinates of the same point in the new axes.

## A motion, written in the old axes

A tracker follows a camera through a video. Between two frames the camera moves, and the tracker reports the motion as a rotation $R$ and a translation $t$:

$$
X \ \longmapsto\ R X + t
$$

A point of the scene that has the coordinates $X$ in the axes of the camera at the first frame has the coordinates $RX + t$ in the axes of the camera at the second frame. Both are written in the convention of the tracker.

Now another program needs this motion, and it uses another convention. The motion itself stays the same, and its numbers change. You need a rotation $R'$ and a translation $t'$ that do the same job in the new axes: for a point with the new coordinates $X'$ at the first frame, $R'X' + t'$ must be its new coordinates at the second frame.

The motion is known only in the old axes. So the route is the one of checkpoint 2:

1. convert the new coordinates $X'$ into the old axes;
2. apply the motion there;
3. convert the result into the new axes.

For example, suppose a tracker reports in OpenCV that the camera rolled about the direction in which it looks, and moved:

$$
R = \begin{bmatrix} \tfrac35 & -\tfrac45 & 0 \\[0.35em] \tfrac45 & \tfrac35 & 0 \\[0.35em] 0 & 0 & 1 \end{bmatrix} \qquad t = \begin{bmatrix} 2 \\ 1 \\ 5 \end{bmatrix}
$$

The three steps turn this into the same motion for OpenGL:

$$
R' = \begin{bmatrix} \tfrac35 & \tfrac45 & 0 \\[0.35em] -\tfrac45 & \tfrac35 & 0 \\[0.35em] 0 & 0 & 1 \end{bmatrix} \qquad t' = \begin{bmatrix} 2 \\ -1 \\ -5 \end{bmatrix}
$$

It is the same roll by the same angle. But the $z$ axis now points the other way, so in the new numbers the roll turns in the other sense.

## Your conventions

Your tracker uses the axes of **{{ src_name }}**: $x$ points {{ src_axes[0] }}, $y$ points {{ src_axes[1] }} and $z$ points {{ src_axes[2] }}. Your program uses the axes of **{{ dst_name }}**: $x$ points {{ dst_axes[0] }}, $y$ points {{ dst_axes[1] }} and $z$ points {{ dst_axes[2] }}.

![The same camera with the axes of your two conventions: on the left those of the tracker, on the right those of your program.](figure:your_conventions)

The tracker reports

$$
R = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad t = {{ pose.t | tex }}
$$

## Task

1. Write the rotation $R'$ of the same motion in the axes of {{ dst_name }}.
2. Write its translation $t'$.

## What to submit

- $R'$, entry by entry as you would write it on paper: three rows of three boxes. Type a fraction as `2/{{ pose.den }}`.
- $t'$: its three entries from top to bottom.

Both must be exact.

## Note

Write down the matrix $S$ of your two conventions first, the one with $X' = SX$. Then test it on a point that you can picture, such as a point straight in front of the camera. This $S$ only moves entries and changes signs, so there is little to compute. Take care instead with which matrix stands on which side.
