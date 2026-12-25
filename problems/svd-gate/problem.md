---
title: One Window, Factored
subject: linalg
rating: 1500
tags: [linear-algebra, svd, motion]
similar: [turn-stretch-turn, a-few-layers-are-enough, nearest-thing-to-an-inverse, lines-that-almost-meet, how-much-an-error-grows, least-squares-gate, lucas-kanade]
skills: [svd, low-rank-approximation, pseudoinverse, homogeneous-least-squares, condition-number]
gist: "Gate of the SVD block, by hand on two three-pixel windows of an optical-flow tracker: the singular values of a window with the unit flow it reads strongest and its readings, the nearest window on an edge and the share of the window that it keeps, the pseudo-inverse with the flow of a frame and the flow that the edge gives, the unit flow a second window reads weakest with its readings, and the condition number of that window before and after it gets a fourth pixel, with how far noise can move each flow."
composer: Fable 5.2
reviewer: Opus 5.6
---
A tracker follows a point through a video. It keeps a small **window** of pixels around the point, and for every new frame it asks how far the window has moved. *One Window, Checked* answered with least squares. But not every answer is worth the same. At a corner the pixels see motion in every direction. On a straight edge they see only motion across the edge, and what the tracker says about motion along the edge is mostly noise.

![Two windows of three pixels. Each pixel is shaded the way its brightness grows, and the arrow is its gradient.](figure:overview)

So the tracker must know what its window can see and what it cannot. It puts the gradients of its pixels into a matrix. The numbers of this matrix do not show what the window can see. Its singular value decomposition does.

This problem is the **gate** of the block *The singular value decomposition*, the seventh block of the linear-algebra track. Its goal is to show whether you can take such a matrix apart, and work with the parts, without help. So its questions come without explanations. If you know the singular value decomposition already, skip the practice problems of the block and start here.

An attempt gives you two windows of three pixels each, and every attempt gets other windows. When your answer to a question does not pass, the question names the skill to work on. Do the practice problem for that skill, then come back for new windows.

## What a window reads

The motion of a window between two frames is its **flow** $f = (u, v)$, in pixels: $u$ to the right and $v$ **down**, as in an image. A **unit flow** is a flow of length 1.

A pixel has a **gradient** $(I_x, I_y)$: how fast its brightness grows to the right, and how fast downwards. When the window moves by the flow $f$, the pixel **reads** the number $I_x\,u + I_y\,v$. This is how much darker the pixel becomes, the $-I_t$ of *One Window, Checked*.

Put the gradient of pixel $i$ into row $i$ of a matrix $A$. Then the readings for a flow $f$ are the vector $A\,f$. The readings $b$ of a real frame have noise in them, so $A\,f \approx b$, and no flow fits exactly.

Vectors are columns, and $\lVert x \rVert$ is the length of $x$. Pencil and paper are enough. The form takes fractions, roots and other expressions: `11/17`, `sqrt(19)`, `3/sqrt(19)`.
