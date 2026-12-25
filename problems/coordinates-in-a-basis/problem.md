---
title: A Grid of Your Own
subject: linalg
rating: 1000
tags: [linear-algebra, geometry, camera]
similar: [mix-two-colours, count-the-solutions, eliminate-by-hand]
skills: [basis-and-dimension]
gist: "Coordinates in a basis by hand: the pixel of a point of a slanted calibration board and the board coordinates of a pixel, a third direction written with the first two and the recipes it adds, and the coordinates of a lamp or a photo in a basis of three, which relight an object from three photos."
composer: Fable 5.2
reviewer: Opus 5.5
---
A camera looks at a calibration board from the side, and from far away. On the board, the corners of the squares form a neat grid. In the image, the same corners form a slanted grid. Every step along the board moves you by one arrow in the image, and every step across the board by another arrow.

![Left: the board, seen from the front. Right: its corners in the image, with $y$ down. The green corner is 1 blue step and 2 orange steps from the marked corner, on the board and in the image.](figure:two_grids)

Now a detector finds a corner at some pixel. Which corner of the board is it? The $x$ and $y$ of the pixel do not say. You need another address: how many blue steps and how many orange steps lead to that pixel from the marked corner. Those two numbers are the **coordinates** of the pixel on the grid of the board, and the two arrows are a **basis**.

So a basis is a set of steps that you choose. The goal of this problem is to know when a set of steps gives every point exactly one address, and how to find that address. Vision chooses its own steps all the time: the squares of a board, the axes of a camera, even three photos of one object.

You need [linear combinations](concept:linear-combinations) and their slanted grid, as in *Mixing Two Colours*, a [matrix times a vector](concept:matrix-vector-product), read by its columns, as in *Where the Basis Lands*, and [elimination](concept:gaussian-elimination), as in *Three Matches, One Affine Map*.

You work by hand, and every attempt gets other numbers. The answers are whole numbers or fractions with small denominators. Type a fraction as it is: `7/3`, not 2.33.

Vectors are columns, but inside a sentence they are written like points, $(x, y)$. A pixel is $(x, y)$ with $x$ to the right and $y$ down, as in an image.
