## The other pixel is just a number

While only $a$ changes, $b$ stays at ${{ show.b }}$. So treat $b$ as a number, and use the rules that you know. In ${{ show.mixed }}$, the number in front of $a$ is ${{ show.mixed_a }}$, and this is its slope. The terms without $a$ do not change at all, so their slope is 0:

$$
\frac{\partial z}{\partial a} = {{ show.ga_f }} = {{ show.ga_n }} = {{ show.ga }}
$$

For the other slope, $a$ is the number:

$$
\frac{\partial z}{\partial b} = {{ show.gb_f }} = {{ show.gb_n }} = {{ show.gb }}
$$

![The score while only $a$ changes (blue), and while only $b$ changes (orange). Green: the slope at the greys of your photo.](figure:one_at_a_time)

So each pixel has an exchange rate of its own. Make the first pixel a little lighter, and the score {% if show.a_up %}rises{% else %}falls{% endif %} about {{ show.a_times }} times as much. Make the second one a little lighter, and it {% if show.b_up %}rises{% else %}falls{% endif %} about {{ show.b_times }} times as much. The {{ show.steeper }} pixel matters more.

*Sobel Gradient Magnitude* uses the word "gradient" for something else. There you walk through the photo, and ask how the grey changes from one pixel to the next. Here you stay at a pixel, change its grey, and ask what that does to the score.

## Held still does not mean 0

The slip is to lose the term ${{ show.mixed }}$, as if the pixel that is held still were black. But $b$ stands still at ${{ show.b }}$, not at 0. With $b = 0$, the slope in $a$ would be ${{ show.ga_black }}$ and not ${{ show.ga }}$.

## Next

So far only one pixel changed at a time. Now both do.
