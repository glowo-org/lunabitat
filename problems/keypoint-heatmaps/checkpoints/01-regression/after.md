## A weight for every place

Go back one page and look at the plot of your errors: a round cloud, a few pixels wide. The network knows roughly where every corner is, and no more than roughly. The reference finds 97% of the corners within 6 pixels, with a median error of 2.1 pixels. What keeps it from being exact is the layer after the flatten.

A convolution uses the same weights at every position, so what it learns from one card holds for a card anywhere. Move the card 8 pixels to the right, and the last feature map of the reference shows the same pattern one cell further right.

The linear layer is the opposite: it has a weight of its own for every feature in every cell. It has to learn what "this feature, in cell (3, 7)" is worth in pixels, and then learn it again for cell (3, 8) from other pictures, because nothing in the layer ties the two together. In the reference that makes 4.7 million weights, and there are 1000 pictures to learn them from.

## Half a picture

One experiment shows it. Train the reference only on the training pictures whose card lies in the left half, about 500 of them. Then test it on cards in each half:

- cards on the left: a median error of 2.8 pixels;
- cards on the right: a median error of 25 pixels.

![The last feature map, 12×12 cells. Blue: the cells where some training card of this experiment had its top-left corner. On the right, the corner falls in a cell (orange) where the linear layer never saw one.](figure:half_a_picture)

On the right it is lost: answering with the same average card for every picture is 23 pixels off. The convolutions respond to a corner there as they do on the left, but the linear layer was never shown what a response over there is worth.

Six pixels was a loose bar. The next checkpoint asks for the same corners and is far less forgiving.
