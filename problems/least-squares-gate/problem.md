---
title: One Window, Checked
subject: linalg
rating: 1400
tags: [linear-algebra, least-squares, motion]
similar: [best-fit-by-hand, what-a-fit-can-reach, damped-and-weighted, response-curve-fit, lucas-kanade]
skills: [least-squares, projection-matrix, qr-least-squares, regularized-least-squares]
gist: "Gate of the least-squares block, by hand on one three-pixel window of an optical-flow tracker: the least-squares flow of a frame with its leftovers and their sum of squares, the projection matrix onto the columns of the gradient matrix and the part of a second frame that no flow explains, a third frame through the factors Q and R, then a weighted flow and a flow damped towards the flow of the frame before."
composer: Fable 5.2
reviewer: Opus 5.5
---
A tracker follows a point through a video. It keeps a small **window** of pixels around the point, and for every new frame it asks one question: how far has the window moved? *Lucas–Kanade Flow* answers it with least squares. Trackers in video stabilisation, visual odometry and augmented reality still work this way.

![An example window. Left: its three pixels. Each is shaded the way its brightness grows, and the arrow is its gradient. Right: the plane of flows. Each pixel accepts the flows on its own line, 1 to 3, and no point lies on all three lines.](figure:overview)

This problem is the **gate** of the block *Least squares*, the fifth block of the linear-algebra track. The practice problems of the block teach. The gate does not teach: it checks, and it tells you, and the roadmap, whether you know the block well enough. If you know the normal equations, projection matrices, a fit through $Q$ and $R$, and weighted and damped least squares already, skip the practice and come straight here.

An attempt gives you one window of three pixels, and asks you questions about it that use what the block teaches. Nothing is explained on the way. Each question says exactly what it asks and which conventions the answer follows, and you type numbers, vectors and matrices into a form. Every attempt gets another window.

When a question does not pass, it names the skill to work on. Do the practice problem for that skill, then come back for a new window.

## What a pixel says

The motion of the window between two frames is its **flow** $f = (u, v)$, in pixels: $u$ to the right and $v$ **down**, as in an image.

A pixel of the window has three numbers. $I_x$ says how fast the brightness grows to the right at that pixel, and $I_y$ how fast it grows downwards. Together they are the **gradient** $(I_x, I_y)$ of the pixel. $I_t$ says how much brighter the pixel is in the new frame than in the frame before. When the window moves by $(u, v)$, the three numbers are tied by one equation:

$$
I_x\,u + I_y\,v = -I_t
$$

Do not forget the minus sign. This is one equation for two unknowns. In the plane of all flows it is a line, and every flow on the line explains this pixel equally well.

The three pixels of a window give three equations, written $A\,f \approx b$. Row $i$ of $A$ is the gradient of pixel $i$, and $b_i$ is $-I_t$ of pixel $i$. Every $I_t$ carries noise, so no flow satisfies all three.

This tracker measures the gradients once, in the frame where the point was picked, and keeps them. So $A$ is the same for every frame of an attempt. Only the $I_t$, and with them $b$, are new in each frame.

Three more conventions hold everywhere. A **leftover** is the measured value minus the fitted one, $e = b - A\,f$. Vectors are columns. A picture of flows has $u$ to the right and $v$ down, so an arrow from its origin points the way the window moves.

Pencil and paper are enough. Every answer is a whole number or a fraction. Type a fraction as it is, for example `-12/11`. A box also takes a sum such as `(2/11)^2 + (6/11)^2`.
