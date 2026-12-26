## One detector for every place

The linear classifier had 2304 weights per class, each tied to one pixel. What it learnt about an arrowhead at the top left told it nothing about an arrowhead anywhere else. Hidden layers on the raw pixels do not help: their weights are tied to pixels just the same, and such a network stays at one in ten here.

A 3×3 convolution has 9 weights for each pair of input and output channel, and uses the same 9 at every position. A stroke seen once, anywhere, improves the detector everywhere. Move the picture, and the feature map moves with it: that is translation **equivariance**.

![The same three weights (white is 1, dark is 0), tied to three pixels or slid over the picture as a kernel. When the arrowhead moves, the tied score drops to 0, and the maximum of the feature map stays 3.](figure:tied_or_shared)

## A pool that forgets the place

A feature map still says *where* each pattern was found, and the question was only *which glyph*. Flatten the last feature map into a linear layer, and every weight of that layer is tied to a place again. The reference network with that ending, trained without augmentation, gets about 30% of the test pictures right. With a global max pool in its place it is in the low 80s.

The pool keeps the strongest response of each feature and throws the *where* away on purpose: that is translation **invariance**. What follows it is checkpoint 1 again, a weighted sum and a bias per class, now over answers to questions like "is there an arrowhead anywhere in this picture?" When the answer is a box or a mask instead of a class, the *where* is exactly what must be kept.

## What the training adds

The architecture decides what a network can learn from 250 pictures, and the training decides whether it does. Two things the reference needs:

- **Random shifts** of every batch. Without them the network memorises: 100% on its training pictures, far less on the test pictures. A shift does not change which glyph a picture shows, so it makes new examples for free, and that alone takes the reference from the low 80s to 99%. The network treats all places alike already. What a shift changes is how the picture falls on the grid of the 2×2 pools, never the same way twice.
- **A steady scale**: the input is standardised (minus the mean of the training pixels, divided by their standard deviation), and [batch normalisation](concept:batch-normalization) does the same for each channel after every convolution. Without its normalisation layers the reference lands around 96%, mostly under the bar.
