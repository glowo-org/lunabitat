---
title: A Grid of Your Own
subject: linalg
rating: 1000
tags: [linear-algebra, geometry, camera]
similar: [mix-two-colours, count-the-solutions, eliminate-by-hand]
skills: [basis]
gist: "Coordinates in a basis by hand: the pixel of a point of a slanted calibration board and the board coordinates of a pixel, a third direction written with the first two and the recipes it adds, and the coordinates of a lamp or a photo in a basis of three, which relight an object from three photos."
composer: Fable 5.2
reviewer: Opus 5.5
---
A camera looks at a calibration board from the side. On the board, the corners of the squares form a neat grid. In the image, the same corners form a slanted grid. Every step along the board moves you by one arrow in the image, and every step across the board by another arrow.

![Left: the board, seen from the front. Right: its corners in the image, with $y$ down. One step along the board is the blue arrow, and one step across it is the orange arrow. The green corner is 1 step along and 2 steps across, on the board and in the image.](figure:two_grids)

Now a detector finds a corner at some pixel. Which corner of the board is it? The $x$ and $y$ of the pixel do not say. You need two other numbers: how many blue steps and how many orange steps lead to that pixel from the marked corner in the middle of the board. Those two numbers are the **coordinates** of the pixel on the grid of the board, and the two arrows are a **basis**.

Vision uses grids of its own all the time. Calibration gives every detected corner its place on the board. The pose of a camera is three axes of its own in space. And three photos of an object under three lamps are enough to make its photo under any other lamp, because the three lamps are a basis too.

So a basis is a set of steps that you choose. This problem asks when a set of steps is good enough to give every point exactly one address, and how to find that address. It opens the block on bases and orthogonality. From earlier problems you need the slanted grid of *Mixing Two Colours*, a matrix read by its columns (*Where the Basis Lands*), the elimination of *Three Matches, One Affine Map*, and the null space of *None, One or a Line of Them*.

You do everything by hand: you type numbers and vectors into a form, and every attempt gets other numbers. The numbers are whole numbers or fractions with small denominators. Keep the fractions as fractions, and type them as they are: `7/3`, not 2.33.

Vectors are written as columns. A pixel is $(x, y)$ with $x$ to the right and $y$ down, as in an image, and the pages draw images that way. Pencil and squared paper are enough.
