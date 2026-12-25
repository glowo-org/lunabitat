---
title: One Window, Checked
subject: linalg
rating: 1400
tags: [linear-algebra, least-squares, motion]
similar: [best-fit-by-hand, what-a-fit-can-reach, damped-and-weighted, response-curve-fit, lucas-kanade]
skills: [least-squares, orthogonal-projection, qr-least-squares, regularized-least-squares]
gist: "Gate of the least-squares block, by hand on one three-pixel window of an optical-flow tracker: the least-squares flow of a frame with its leftovers and their sum of squares, the projection matrix onto the columns of the gradient matrix and the part of a second frame that no flow explains, a third frame through the factors Q and R, then a weighted flow and a flow damped towards the flow of the frame before."
composer: Fable 5.2
reviewer: Opus 5.5
---
A tracker follows a point through a video. It keeps a small **window** of pixels around the point, and for every new frame it asks how far the window has moved. The pixels never agree on one motion, so the tracker takes the motion that fits all of them best. *Lucas–Kanade Flow* works this way, and so do trackers in video stabilisation and augmented reality.

This problem is the **gate** of the block *Least squares*, the fifth block of the linear-algebra track. Its goal is to show whether you can work with such a fit without help, so its questions come without explanations. If you know least squares already, skip the practice problems of the block and start here.

An attempt gives you one window of three pixels and follows it through several frames. Every attempt gets another window.

When your answer to a question does not pass, the question names the skill to work on. Do the practice problem for that skill, then come back for a new window.

## What a pixel says

The motion of the window between two frames is its **flow** $f = (u, v)$, in pixels: $u$ to the right and $v$ **down**, as in an image.

A pixel has three numbers. $I_x$ says how fast the brightness grows to the right at that pixel, and $I_y$ how fast it grows downwards. Together they are its **gradient** $(I_x, I_y)$. $I_t$ says how much brighter the pixel is than in the frame before. One equation ties them to the flow:

$$
I_x\,u + I_y\,v = -I_t
$$

In the plane of all flows this equation is a line. The pixel accepts every flow on its line.

![An example window. Left: its three pixels. Each is shaded the way its brightness grows, and the arrow is its gradient. Right: the line of each pixel in the plane of flows. No point lies on all three.](figure:overview)

The three equations of a window are written $A\,f \approx b$. Row $i$ of $A$ is the gradient of pixel $i$, and $b_i$ is $-I_t$ of pixel $i$. The gradients are measured only once, so $A$ stays the same in every frame of an attempt, and only $b$ is new.

A **leftover** is the measured value minus the fitted one, $e = b - A\,f$. Vectors are columns.

Pencil and paper are enough. Every answer is a whole number or a fraction, and it must be exact: type a fraction as it is, for example `-12/11`.
