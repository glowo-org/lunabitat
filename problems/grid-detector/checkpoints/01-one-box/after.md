## The name is easy, the box is not

Go back one page and look at your worst pictures. The reference names the right glyph in all 400 pictures of the sample test. Every picture it gets wrong, it gets wrong by its box: 73% of its boxes reach an IoU of 0.5, and only 24% reach 0.75. Your network will be much the same.

You met the reason in *Locating Keypoints with a CNN*. The convolutions find the glyph wherever it is, but the linear layers have a weight of their own for every feature in every place. What they learn about a glyph at the top left tells them nothing about one at the bottom right, and 1000 pictures do not show every glyph everywhere. So the box is only roughly right.

Small glyphs suffer most. In the half of the test glyphs with the larger boxes, 88% of the boxes reach an IoU of 0.5, in the smaller half 59%. The error in pixels is much the same for both, but IoU counts it in proportion to the box.

![The same error, 2 pixels to the right and 2 down, on a box of 12×12 and on one of 40×40. Green: the true box. Orange: the answer.](figure:same_error)

## Four numbers

One thing about this network has nothing to do with how well it was trained. Its last layer has four numbers for a box and five scores for a class. That was the right size for these pictures: every one of them holds exactly one glyph.
