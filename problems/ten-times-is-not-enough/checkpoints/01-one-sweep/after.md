## Nobody asks twice

![One sweep over two maps. The second map is the first one, turned by half a turn. Blue: kept. Red: lost.](figure:with_and_against)

Look at the second map, and follow the sweep. It comes to the top pixel of the chain first. None of its neighbours is kept yet, so the answer is no. At the end of the chain, the sweep reaches the weak pixel beside the strong one, and keeps it. Now the pixel above it would get another answer. But the sweep has already passed that pixel, and nobody asks twice.

So a pixel that has just been kept helps only the neighbours that are still to come:

![A pixel that has just been kept, and the ways to its 8 neighbours. Blue: the sweep asks them later. Red: it has asked them before.](figure:eight_neighbours)

Still to come are the pixel to the right and the three below. In these four directions the sweep follows a chain, however long it is. The other four directions run **against** the sweep. In these it follows a chain for only one step: from the strong pixel to its neighbour, because the strong pixel is kept before the sweep begins.

## Left is not always against

The slip is to think that a chain to the left is always lost, because the sweep goes to the right. Look at the blue arrow at the bottom left. A step down and to the left is fine: the whole row below comes later.

## Next

The author of the program has seen your map, and has an answer to it. If one sweep cannot follow every chain, then make more of them, and not all in the same direction.
