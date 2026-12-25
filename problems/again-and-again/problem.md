---
title: Again and Again
subject: linalg
rating: 1200
tags: [linear-algebra, motion, filtering]
similar: [directions-that-stay, one-map-two-bases, rotate-about-centre, gaussian-blur]
skills: [diagonalization, power-iteration]
gist: "Powers of a matrix by hand, through its eigenvectors: the state of a coasting tracker some frames ahead and the state where it comes to rest, from its coordinates in the eigenbasis, the matrix of n steps as V L^n V^-1, a three-pixel blur after k passes, and three steps of power iteration with a Rayleigh quotient."
composer: Fable 5.2
reviewer: Opus 5.6
---
A tracker follows a car across the image, and the car passes behind a pillar. Until the detector sees it again, the tracker can only predict. One matrix takes the car's position and velocity from this frame to the next, and for every further frame the same matrix is applied again. A blur works in the same way: one pass is one matrix, and a stronger blur is the same pass, again and again.

So vision often needs $A^n x$: one map $A$, applied $n$ times to a vector $x$. You can multiply $n$ times, but then you know one vector and nothing more. Does the prediction come to rest somewhere? Does the detail of the image die out, and how fast?

![One point $x$ under the same map $A$, three times. The black points follow a curve. Look at their pieces along the two eigenvectors instead: the blue dots along $v_1$, and the orange, dashed pieces along $v_2$.](figure:again_and_again)

The goal of this problem is to say what a map does when it is applied again and again, without multiplying again and again: where a vector is after any number of steps, and what is left of it in the long run. The eigenvectors of the map make this possible.

You need [eigenvalues and eigenvectors](concept:eigenvalues-and-eigenvectors) of a small matrix, as in *Directions That Stay*, and [coordinates in a basis](concept:basis-and-dimension), which the [inverse](concept:matrix-inverse) of the basis matrix gives, as in *Same Map, Other Axes*. You type numbers, vectors and matrices into a form, and every attempt gets other numbers.

Vectors are columns, and a matrix acts on the vector to its right. Many answers are powers of fractions. You do not have to multiply them out: an entry may be an expression with `+ - * / ^`, such as `2/3` or `5*(3/7)^4`.
