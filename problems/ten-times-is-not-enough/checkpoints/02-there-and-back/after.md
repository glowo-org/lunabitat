## Every change between forward and backward costs a sweep

Look at a chain that goes up, down, up, down, like a row of teeth:

![A row of teeth. Blue: kept by a forward sweep. Orange: kept by a backward sweep. The number says in which sweep.](figure:row_of_teeth)

A step up needs a backward sweep, and a step down needs a forward one. So after every step the chain has to wait for the next sweep. The first sweep keeps two pixels, because the strong one is kept from the start. Every later one keeps only one more. This map has 11 weak pixels, and it needs 10 sweeps.

Join four such rows at their ends, and the map needs 40:

![Two long chains. Red: what the program with 12 sweeps loses.](figure:long_and_toothed)

The slip is to make the chain as long as possible. The columns have 77 weak pixels, the teeth only 50. But a column runs in one direction from end to end, and one sweep follows it all the way. So the columns need only 7 sweeps. Length alone costs nothing. What costs a sweep is each change between steps that need a forward sweep and steps that need a backward one.

Did a search find your map? Follow the numbers from the strong pixel to the last one. That chain also changes between forward and backward again and again.

A random map almost never holds a chain like this: half of the author's 10,000 maps needed 2 sweeps or fewer, and none needed more than 12. So that test said nothing about such chains.

## Stop when nothing changes

A larger number would not repair the program. In a picture of $1000 \times 1000$ pixels there is room for rows of teeth that need more than 300,000 sweeps. Ten times is not enough, and no other fixed number is enough for every picture.

A correct program lets the picture decide: it goes on until a whole sweep keeps nothing new. Then none of the weak pixels that are left has a kept neighbour, and another sweep would change nothing either.

Reinforcement learning has such sweeps too. **Value iteration** finds out how good every place in a maze is, by going over all the places again and again. A place far from the goal may learn of it only after many sweeps. So one usually does not fix their number, but stops when a sweep changes almost nothing.

## Next

Such a program is right on every map, but with many changes between forward and backward it becomes slow. In *Canny Edges*, the problem to practise next, a picture has up to a million pixels, and you need a way to follow a chain without sweeping over all of them.
