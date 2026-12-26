## Where the curve turns, its slope is 0

Before the valley the loss falls, so its slope is negative. After it the loss climbs, and the slope is positive. In between, at the bottom, the slope is 0. On top of the hump it is 0 too.

So take the slope at any epoch, and ask where it is 0. The ${{ D }}$ below the line stays as it is:

$$
L'(t) = {{ show.slope }} = -\frac{3}{ {{- D -}} }\,(t^2 - {{ show.sum }}\,t + {{ show.product }})
$$

Now look for two numbers that add up to {{ show.sum }} and have the product {{ show.product }}. They are {{ show.valley }} and {{ show.hump }}, so

$$
L'(t) = -\frac{3}{ {{- D -}} }\,(t - {{ show.valley }})(t - {{ show.hump }})
$$

and this is 0 at $t = {{ show.valley }}$ and at $t = {{ show.hump }}$.

Both turns are whole epochs here, so a table of the loss at every epoch would show them too. But a turn can also lie between two epochs, and then only the slope finds it exactly.

## Which one is the valley?

The slope is 0 at both, so that alone does not tell you. Look at the sign of the slope on the two sides:

![Left: your loss, flat at both turns. Right: its slope. Where the slope is below 0, the loss falls; where it is above 0, the loss climbs.](figure:loss_and_slope)

At $t = {{ show.valley }}$ the slope goes from negative to positive: the loss falls, then climbs. That is the valley. In mathematics it is a **local minimum**: lower than every moment close by. At $t = {{ show.hump }}$ the slope goes from positive to negative. That is the hump, a **local maximum**.

The slip is to find a slope of 0 and to stop there. At $t = {{ show.hump }}$ the slope is 0 as well, and there the loss is higher than at any moment close by.

## Next

The valley is lower than all the moments around it. Is it also the best moment of the whole run?
