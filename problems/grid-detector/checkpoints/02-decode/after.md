## Each cell answers relative to itself

No cell told you where it is. It said "0.25 of the way down from my top edge", and your decoder added the row $i$ and the column $j$. A convolution applies the same weights in every cell, so it can describe what lies around a cell, and it cannot know *which* cell it is. Leave $i$ and $j$ out, and every box lands in the top-left cell: the reference decoder's score on the sample test falls from 0.929 to 0.000.

The size is relative too, to the anchor. An error of 0.1 in $t_w$ is a box 10% too wide, whether the glyph is 12 pixels wide or 40, and that is how IoU counts as well.

Since each cell answers only for itself, the number of glyphs no longer matters. No glyph: every cell says no. Six glyphs: six cells say yes, and twenty would be no different. Keep only the best cell of every picture, which is all a network with one box can offer, and the score is 0.280.

## Several cells, one glyph

The sample has 661 glyphs and 2996 cells with an objectness above one half: more than four cells for every glyph. Only one detection can take a glyph. Every other one is a false positive, and it comes with a high score.

![A small example. Three cells report one glyph, each with a centre inside itself and a score. NMS keeps the box with the highest score and removes the two that overlap it.](figure:three_answers)

- Without NMS the score is 0.728.
- With NMS at an IoU of 0.5 it is 0.929.

NMS is not learnt. It is a rule applied to the output of the network.

## Next

All the numbers were handed to you. In a real detector every one of the 1440 per picture comes out of a network, and something had to teach 144 cells when to say yes.
