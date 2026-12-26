## Only the ending changed

Your network finds at least 85% of the corners within half a pixel, where the network of checkpoint 1 found one in 25. To see where the difference comes from, take the reference of checkpoint 1 and keep its five convolutions. Put a 1×1 convolution, four 12×12 heatmaps and a soft-argmax in place of the flatten and the linear layers, and train it the same way:

- with the linear layers: a median error of 2.1 pixels, 4% of the corners within half a pixel;
- with heatmaps and a soft-argmax: a median error of 0.38 pixels, 66% within half a pixel.

The linear layers had to learn what every cell is worth in pixels. A soft-argmax has nothing to learn about places: the position of a cell is its index, the $i$ and $j$ of the formula.

## Move the card, and the answer moves

After checkpoint 1 you saw the regression network trained on cards in the left half of the picture: 2.8 pixels of error on the left, 25 on the right. The same experiment with the reference of this checkpoint, trained without its mirrored copies so that it never sees a card on the right:

- cards on the left: a median error of 0.27 pixels;
- cards on the right: a median error of 0.27 pixels.

No weight in this network belongs to a place. Shifting the card shifts the heatmap (exactly for whole cells of its coarsest map, very nearly for any other shift), and the soft-argmax follows. That is translation **equivariance**, kept from the first layer to the answer.

![A small example, not a trained network. The card moves three cells to the right, the heatmap $p$ of its top-left corner moves with it, and so does the mean (green).](figure:map_moves)

## Between two cells

In the figure the corner lies a third of the way from one cell to the next, and the two cells share the weight two to one. The mean says so, and the largest cell alone cannot.

Finer cells make the mean more exact. With the 48×48 heatmaps of the reference instead of 12×12, again without mirrored copies, 90% of the corners are within half a pixel instead of 66%. Take the reference one step further, to heatmaps as fine as the picture, and read the same maps in two ways:

- with a soft-argmax: 95% of the corners within half a pixel;
- with a hard argmax: 62%.

A mean has one weakness: with two cards in the picture, it would lie between them, where there is nothing. Networks that look for many objects read the peaks of the map instead.

Networks that find the joints of a body often end in $K$ maps instead of $2K$ numbers. Now you know what that buys: an answer that stays where the evidence is, learnt once for every position.
