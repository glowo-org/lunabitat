## It knows what, and only roughly where

Go back one page, to the test scenes you got most wrong. The last picture of each row marks your wrong pixels: red when they lie along an outline, yellow anywhere else. If your network is anything like the reference, there is hardly any yellow. Of the wrong pixels of the reference, **95% lie along an outline**: in the pixels that touch a boundary, where only 8% of all pixels are. There it is right 92% of the time, and everywhere else 99.96%.

So the network knows *what* everything is, almost without fail, and it knows *where* each thing is only to within a pixel or two.

## Both come from the pools

Three pools are why a cell of the 8×8 bottleneck sees whole stars and squares. They are also why that cell stands for a patch of 8×8 pixels. A [max pool](concept:pooling-and-strides) keeps the strongest response in its window and forgets where in the window it was.

![One feature that responds to outlines (white), on two patches of 8×8 pixels. The point of a star lies in a different place in each, and three max pools leave the same number.](figure:one_cell)

A classifier wants exactly that. A segmentation network needs the "where" back, and the decoder has to redraw the outline through every patch from the numbers that describe it, 256 per cell in the reference. It learns to do that roughly, and smooths away corners and points.

The mean IoU hardly minds: it counts pixels, and most pixels of these shapes lie well inside the outline. Not everything worth segmenting is that thick.
