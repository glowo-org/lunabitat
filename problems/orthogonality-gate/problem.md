---
title: A Marker, Checked
subject: linalg
rating: 1300
tags: [linear-algebra, geometry, camera]
similar: [coordinates-in-a-basis, one-map-two-bases, where-the-camera-stands, straighten-a-frame, homography-dlt, camera-projection]
skills: [basis, change-of-basis, gram-schmidt, orthogonal-matrix]
gist: "Gate of the orthogonality block, by hand on one square marker in front of a camera: the marker coordinates of a pixel and the pixel of a marker point, the pixel matrix of a map given on the marker and a vector moved into a second marker's basis, the rotation and the triangular factor that Gram-Schmidt makes of two raw edge directions, then the camera's place and a measured point carried back through the pose."
composer: Fable 5.2
reviewer: Opus 5.5
---
A black and white square is printed on a sheet of paper, and a camera sees it. The square is a **fiducial marker**: a pattern that is easy to find in an image, with four corners that can be measured well. A robot finds its charging dock with one, and augmented reality draws on top of one. For that, a program has to go back and forth between two sets of coordinates: the camera's, and the marker's own, which start at one corner and count along its edges.

![An example marker with its corner $o$ and the two edges that start there, the first in blue and the second in orange. Left: as it is printed. Right: in the image of a camera that sees it from far away, at a slant.](figure:overview)

This problem is the **gate** of the block *Bases, change of basis and orthogonality*, the fourth block of the linear-algebra track. Its goal is to show whether you can go between such coordinates without help, so its questions come without explanations. If you know bases and orthogonal matrices already, skip the practice problems of the block and start here.

An attempt gives you one marker in front of a camera. Every attempt gets another marker, and a question may be asked in another way.

When your answer to a question does not pass, the question names the skill to work on. Do the practice problem for that skill, then come back for a new marker.

Three conventions hold everywhere:

- Vectors are columns, and a matrix acts on the vector to its right.
- A pixel is $(x, y)$ with $x$ to the right and $y$ down, and the pages draw images that way.
- The camera has the axes of OpenCV: $x$ points right, $y$ points down and $z$ points forward, the way the camera looks.

Pencil and paper are enough. Every answer is a whole number or a fraction, and it must be exact: type a fraction as it is, for example `5/7`.
