## One small pixel stands for sixteen

Look at one row of a photo with thin stripes:

![Top: 32 pixels of a photo. The program keeps those with an orange frame. Middle: what it keeps, one pixel of every four. Bottom: the mean of every four.](figure:picked)

A small pixel stands for 4 by 4 pixels of the photo. `gray[::4, ::4]` keeps one of these sixteen and drops the other fifteen. On a wall all sixteen are alike, so nothing is lost. On a striped shirt some are dark and some are light, and the one that is kept decides alone.

Now follow the orange frames. A dark and a light stripe together are almost 4 pixels wide, but not quite. So every frame falls on nearly the same place of a stripe as the one before, only a little further on. For a while they all fall on dark stripes, and then for a while on light ones. That makes one broad dark stripe and one broad light one, and nobody has drawn them. False patterns like these are called **aliasing**.

The repair is to let all sixteen count, and take their mean:

```python
    small = gray.reshape(side // 4, 4, side // 4, 4).mean(axis=(1, 3))
```

`reshape` cuts the picture into blocks of 4 by 4: axes 1 and 3 count the pixels inside a block. In the bottom row of the figure, every mean has two dark and two light pixels in it, so all of them are one even gray.

![Left: the training picture from the beginning. Right: the same photo after the repair. Only faint traces are left.](figure:both)

A little is left, because a dark and a light stripe do not fill a block of four exactly.

In the judge's pictures, the false stripes go down from about 80 gray levels to about 3. A blur works too, if it comes before the pixels are dropped and is wide enough: [smooth first, then keep every fourth pixel](concept:anti-aliased-downsampling).

## Afterwards is too late

The slip is to keep `gray[::4, ::4]` and to smooth the small picture. By then, fifteen of sixteen pixels are gone. A false stripe is several small pixels broad, and no smoothing can know that it is false. The mean of 3 by 3 small pixels still leaves about 60 of the 80 gray levels, and it damages the sides of everything else.

Parmar, Zhang and Zhu (2021) found that common programs for resizing drop pixels without enough smoothing too, and that this changes the scores by which image generators are compared.

## Next

*Gaussian Pyramid* halves a picture again and again. Practise with it next: there you smooth with weights that are not all equal, and the pixels near the middle count more.
