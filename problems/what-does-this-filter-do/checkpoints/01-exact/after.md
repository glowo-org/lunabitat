## One pixel on black

![The picture is black except for one pixel. Each letter stands for a weight. In the reply, $a$ (orange) is at the bottom right.](figure:pixel_and_reply)

Send a picture that is black except for one pixel, and give this pixel the value 1. Then at most one of the nine products in a sum is not 0. So each of the nine pixels in the middle of the reply shows a single weight, and nothing is mixed.

But look at where the weights appear. Take the pixel of the reply just to the left of the middle. From there, the pixel of 1 is the neighbour on the right, so you see the weight on the right, $f$. It is like this in every direction: the weights come back **turned by half a turn**. Turn them back, and you have the filter:

```python
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 1
    return act(picture)[::-1, ::-1]
```

A picture of 3 by 3 pixels is enough here: around these nine, the reply would only have zeros.

The slip is to return the reply as it comes. If you try your code only on filters that look the same after half a turn, as many blurs do, you never notice.

## Why one pixel is enough

A filter treats every place alike. The same pixel somewhere else gives the same nine numbers there, and a pixel of 200 gives 200 times these numbers. Any picture is many single pixels added together, and its reply is all their replies added together.

So this one reply tells you what the filter does to every picture. It is called the **impulse response** of the filter. The blur of a telescope is measured in the same way: from the picture of a star, a single point of light.

## Next

The button in the app does one more thing before it replies. After that, one pixel on black no longer shows you all the weights.
