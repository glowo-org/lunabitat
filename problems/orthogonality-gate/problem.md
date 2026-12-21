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
A black and white square is printed on a sheet of paper, and the sheet lies on a table. A camera that sees the square can work out where the camera itself stands. The square is a **fiducial marker**: a pattern made to be found quickly in an image, with four corners that can be measured well. ArUco markers and AprilTags are the common kinds. Augmented reality draws on top of them, robots find their charging dock with them, and some calibration boards are covered with them.

![An example marker. Left: the marker as it is printed, with its corner $o$ and the two edges that start there, the first in blue and the second in orange. Right: the same marker in the image of a camera that sees it from far away, at a slant.](figure:overview)

This problem is the **gate** of the block *Bases, change of basis and orthogonality*, the fourth block of the linear-algebra track. The four practice problems of the block teach. The gate does not teach: it checks, and it tells you, and the roadmap, whether you know the block well enough. If you know bases, changes of basis, orthogonal matrices and the Gram–Schmidt process already, skip the practice and come straight here.

An attempt gives you one marker in front of a camera, and asks you questions about it that use what the block teaches. Nothing is explained on the way. Each question says exactly what it asks and which conventions the answer follows, and you type numbers, vectors and matrices into a form. Every attempt gets another marker, and a question may be asked in another way.

When a question does not pass, it names the skill to work on. Do the practice problem for that skill, then come back for a new marker.

Three conventions hold everywhere. Vectors are columns, and a matrix acts on the vector to its right. A pixel is $(x, y)$ with $x$ to the right and $y$ down, and the pages draw images that way. The camera has the axes of OpenCV: $x$ points right, $y$ points down and $z$ points forward, the way the camera looks.

Pencil and paper are enough. Every answer is a whole number or a fraction; type a fraction as it is, for example `5/7`.
