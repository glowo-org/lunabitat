## One right answer for every place

From the same 1000 pictures, the network of checkpoint 1 scores 0.002 and yours at least 0.85. A picture with four glyphs has four right answers, and a network with one box has to give them all at once. A cell is asked only about its own 8×8 pixels, and for one cell there is one right answer: this glyph, or nothing.

![Four glyphs. Left: the mean of their four boxes (orange) is a box around nothing. Right: four cells each answer for one glyph, and the others say "nothing here".](figure:between_or_each)

## What one cell learns, all cells know

The grid is better even where one box would do. Train the reference of this checkpoint on the pictures of checkpoint 1, one glyph each, and keep its best detection for every test picture:

- right, with an IoU of at least 0.5: 97% of the pictures, against 73% for the network with one box;
- an IoU of at least 0.75: 87%, against 24%.

The linear layers of checkpoint 1 had over a million weights, each tied to one place of the map. Here the last layer is a 1×1 convolution, 1290 weights used in every cell alike, so a glyph seen in one cell teaches all of them.

That works only because a cell answers relative to itself. Ask the cells for the centre in picture coordinates instead, as a fraction of the 96 pixels, and the same network scores 0.018. The same weights in every cell cannot give a number that depends on which cell it is.

## NMS, this time

Take the NMS out of the reference, and its score on the sample test goes from 0.947 to 0.941, a smaller difference than between two runs of the same code. In checkpoint 2 the same step was worth 0.2. What changed is the training: you taught exactly one cell to say yes for each glyph, and its neighbours to say no. A neighbour that still fires does so with a low score, late in the ranking, where a false positive costs little. A detector that trains several cells for each object depends on NMS.

Your network is closest to **YOLOv2** (2017): the cell that holds the centre of an object is responsible for it, the centre is a sigmoid offset inside the cell, and the size is $e^{t}$ times an anchor. YOLOv2 has several anchors in every cell, so that one cell can answer for objects of different shapes.
