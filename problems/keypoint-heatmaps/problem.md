---
title: Locating Keypoints with a CNN
subject: cv
rating: 1700
tags: [keypoints, cnn, learning, localization]
similar: [document-corners, linear-to-cnn, unet-segmentation]
skills: [keypoint-heatmaps, u-net, data-augmentation]
composer: Fable 5.2
reviewer: Opus 5.6
gist: Train CNNs in PyTorch that locate the four corners of a card among clutter, first by regressing the coordinates (85% within 6 px), then as heatmaps read with a soft-argmax (85% within 0.5 px), within a GPU time budget.
libraries: [torch]
needs: [gpu]
---
A classifier says *what* is in a picture. A great deal of vision asks *where* instead: the joints of a body, the landmarks of a face, the corners of the page a scanner app has to flatten. Such points are called **keypoints**.

Each picture here is 96×96 and grey, and shows one **card** on a desk: a bright quadrilateral with a few dark lines of "text" on it. It is seen at a slight angle, so its opposite sides are not quite parallel, it is turned by at most 25° either way, and it lies anywhere, completely inside the picture. There is clutter: stray strokes over the desk and the card, faint discs, a textured desk, uneven light, lens blur and sensor noise.

The goal is to know how to ask a network *where*. The card can lie anywhere, and a corner is rarely at the centre of a pixel, so the answer has to hold at every place and be finer than a pixel.

The keypoints are the card's four **corners**:

- A corner is a point $(x, y)$: $x$ runs along the columns and $y$ along the rows, in pixels. The centre of the top-left pixel is $(0, 0)$.
- The corners come in the order **top-left, top-right, bottom-right, bottom-left**. The card is never turned by more than 25°, so its top-left corner is also the one you would call top-left in the picture.
- Every corner is at least 3 pixels inside the picture, and no stray stroke comes within 3 pixels of one.

![Left: a card and its corners, in their order. Right: the pixels around corner 1, with a dot at the centre of each. The corner lies between the dots.](figure:card)

You train networks in PyTorch inside `solve`, on the GPU and within a time budget, on 1000 pictures with their corners, and return the corners of 500 pictures they have not seen.

A corner counts as found when your point is within $r$ pixels of the true one, and a test passes when a large enough share of its 2000 corners are found. Papers call this measure **PCK**, the percentage of correct keypoints. Each checkpoint names its $r$ and its share.

In *Find the Document Corners* you found such corners with rules made by hand. The judge checks only the points, so rules would be judged the same way here; the lesson is in the network.
