## Every weight needs room

A sum that was cut tells you only that it was too small or too large. So choose pictures in which every weight has room in at least one reply.

On black, every sum starts at 0, and a negative weight has no room. So start from an even gray, with every pixel at 50. A filter whose weights add up to 1 returns this gray as it is. Now make one pixel brighter, 100 in place of 50. At this pixel and around it, the reply changes by 50 times a weight: it goes up for a positive weight, and down for a negative one. Down to 0 there is room for a change of 50, so you can now see negative weights too, down to $-1$.

An edge filter is harder. Its weights add up to 0, so the even gray comes back as 0, and the negative weights are cut again. For them, make the pixel **darker** than the gray, 0 in place of 50. Then a negative weight makes the reply go up.

![An edge filter, and its replies to a bright pixel and to a dark one. The first reply shows the positive weights, the second the negative ones, turned as before. Each picture goes on around what you see here, in the same gray.](figure:two_pixels)

So the bright pixel shows every positive weight, and the dark one every negative weight. The third call is the even gray alone, to compare them with:

```python
def solve(act):
    picture = np.full((5, 5), 50)
    gray = act(picture)
    picture[2, 2] = 100
    bright = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    weights = np.where(bright > gray, bright - gray, gray - dark) / 50
    return weights[1:4, 1:4][::-1, ::-1]
```

The picture is 5 pixels wide and high, so that the zeros outside it do not reach the nine pixels that you read.

## How far from the gray?

The slip is to go as far as possible: a white pixel and a black one, on a gray of 128. Take a sharpener with 2.6 in the middle. For this weight the white pixel gives a sum of about 458, and the black one a sum of about $-205$. Both are cut. With a gray of 50 and pixels of 100 and 0, no sum that you read is above $50 + 3 \cdot 50 = 200$.

Too close to the gray is no better. Rounding can move a sum by 0.5. For a pixel only 10 away from the gray, that is $\frac{0.5}{10} = 0.05$ in a weight, and too much. For a pixel 50 away it is $\frac{0.5}{50} = 0.01$.

## Next

The edge filter in the figure is one of the two in *Sobel Gradient Magnitude*. Practise with that problem next: there you apply both of them to find the edges in a photo.
