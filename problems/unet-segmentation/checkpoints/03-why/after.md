## The *where* never went through the bottleneck

Your explanation passed. Here is the one this problem gives. Where yours differs, work out which is right.

The last block of the decoder, at 64×64, has two inputs:

- **The upsampled map** has been through the bottleneck, where a value sees whole shapes. So it knows *what*: a star around here, a wire somewhere in this patch. It is blurred, because every one of its values comes from cells of 8×8 pixels.
- **The encoder's first map** was never pooled, so it knows *where*: an edge runs through exactly this pixel. What the edge is part of, it cannot tell: each of its values has seen only a 5×5 window.

![A sketch of 24×24 pixels with a wire (cyan) and the point of a star (pink). Left: what is there, in cells of 8×8. Middle: where the edges are, without names. Right: the mask.](figure:two_maps)

Neither can do the job alone. You saw the wires without skips. And four convolutions without any pooling score 0.59 on the scenes of checkpoint 1: in the middle of a disc they see only flat grey. Put side by side, they leave the block an easy question: this edge, to the pixel, belongs to the star that the coarse map says is here. The skip does not make the decoder better at redrawing detail. It spares the decoder the redrawing.

## How fine a skip has to be

Keep one skip, drop the other two, and train again. The mean IoU was 0.984 with all three and 0.846 with none:

- only the 64×64 skip: 0.982, as good as all three;
- only the 16×16 skip: 0.929. Its cells are 4×4 pixels, and a wire is thinner than that.

The decoder draws as finely as the finest map it gets.

## Why not pool less

Without skips, every pool is a trade. From three pools to one, the IoU of the wires rises from 0.69 to 0.89, and that of the squares falls from 0.95 to 0.86: a cell now sees too little of a shape to tell a square from a disc. Two pools can pass checkpoint 2, for four or five times the computing of the network with skips, but only because these shapes are at most about 30 pixels across. In a photograph things are hundreds of pixels across, and no compromise is left. Skips let a network pool as much as the "what" asks for and still draw to the pixel.

That is what the U-Net was made for (Ronneberger, Fischer and Brox, 2015): in microscope images, the line between two touching cells is a few pixels wide, and it is the whole task.

In a ResNet, "skip connection" means something else: it hops over two or three layers and is added back, so that very deep networks train at all. When a paper draws such an arrow, ask what it carries.
