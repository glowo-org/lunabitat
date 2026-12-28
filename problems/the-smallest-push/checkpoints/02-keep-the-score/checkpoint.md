---
title: Keep the score
kind: answer
fields: [makeup]
label_makeup: "The slopes are ${{ show.ga }}$ in $a$ and ${{ show.gb }}$ in $b$, and $a$ goes up by ${{ show.da }}$. How much $b$ has to change, with its sign, so that by the slopes the score stays the same"
---
In your photo, the score has the slope ${{ show.ga }}$ in $a$ and the slope ${{ show.gb }}$ in $b$.

Now the first pixel gets a little lighter: $a$ goes up by ${{ show.da }}$. That alone would change the score. But the second pixel may change too, and it can bring the score back to where it was.

![Every point is a pair of greys, with $a$ to the right and $b$ upwards. The black point is your photo. $a$ has changed (blue), and $b$ may go up or down.](figure:one_has_moved)

From here on, you work out what a change does **by the slopes**: you act as if both slopes stayed exactly as they are in your photo, however the greys change. For small changes this is nearly true, and you do not need the long formula any more.

## What to submit

How much $b$ has to change so that, by the slopes, the score stays the same. Type the change, not the new grey. It is positive if the second pixel gets lighter, and negative if it gets darker.
