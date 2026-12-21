---
title: When the Data Cannot Decide
subject: linalg
rating: 1400
tags: [linear-algebra, least-squares, motion]
similar: [best-fit-by-hand, what-a-fit-can-reach, lucas-kanade, harris-response, count-the-solutions]
skills: [regularized-least-squares, least-squares]
gist: "Weighted and damped least squares by hand on two windows of an optical-flow tracker, one at a corner and one on an edge: the weighted flow, the normal flow, the damped flow and what it costs in squared leftovers, and the flow damped towards a prior."
composer: Fable 5.2
reviewer: Opus 5.5
---
A tracker follows a point from one video frame to the next. *Lucas–Kanade Flow* does it with a small window around the point. Every pixel of the window gives one equation for the motion, and least squares finds the motion that fits all of them best.

This works at a corner, where the pixels see the brightness change in different directions. On a straight edge it fails.

![An edge seen through a small window. Between two frames it moved from the solid line to the dashed line. Each arrow is a motion of the edge that turns the first view into the second. The green one goes straight across the edge. Through the window you cannot tell the three apart.](figure:aperture)

Look at the picture. The edge may have moved straight across. It may also have moved across and a long way along itself. Inside the window both look the same. So every pixel of the window says the same thing, and one direction of the motion stays open. The equations cannot decide it. *Lucas–Kanade Flow* gives up on such a window and answers $(0, 0)$.

A tracker can skip such points. But sometimes you need a flow there too. Then you change the least-squares problem a little, in two ways.

- You let some equations **count more** than others. A pixel in the middle of the window is more likely to move with the tracked point than a pixel at the rim.
- You add what you believe **before** you look at the data: that the motion is small, or that it is close to the motion of the last frame. Where the data cannot decide, this belief decides.

The first is called **weighted** least squares. The second is called **regularised** or **damped** least squares. They sound like two new methods. In this problem you will find that both are the least squares you know, on a system with an equation changed or a few equations added.

You need the normal equations and the leftovers of *The Line Nobody Is On*, the projection onto a direction from *Along the Line and Away from It*, and a system with a whole line of solutions from *None, One or a Line of Them*.

These conventions hold for the whole problem:

- The motion of a window between the two frames is its **flow** $f = (u, v)$, in pixels: $u$ to the right and $v$ **down**, as in an image.
- A picture of flows has $u$ to the right and $v$ down too. An arrow from the origin of such a picture points the way the window moves.
- A pixel has three numbers. $I_x$ says how fast the brightness grows to the right at that pixel, and $I_y$ how fast it grows downwards. Together they are the **gradient** $g = (I_x, I_y)$ of the pixel. $I_t$ says how much brighter the pixel is in the second frame than in the first.
- A pixel gives the equation $I_x\,u + I_y\,v = -I_t$. Do not forget the minus sign.
- All the pixels of a window together are $A\,f \approx b$. Row $i$ of $A$ is the gradient of pixel $i$, and $b_i$ is $-I_t$ of pixel $i$.
- A **leftover** is the measured value minus the fitted one, $e = b - A\,f$, as in *The Line Nobody Is On*.
- In the last two problems of this block the unknowns were called $w$. Here the unknowns are $u$ and $v$, and the letter $w$ is a **weight**, as in most books.
- Vectors are columns.

You do everything by hand: you type numbers, vectors and matrices into a form, and every attempt gets other numbers. The data are whole numbers, and every answer is a whole number or a fraction. Keep the fractions as fractions, and type them as fractions too, such as `-7/12`. A box also takes a sum such as `(3/7)^2 + (5/7)^2`. Pencil and paper are enough.
