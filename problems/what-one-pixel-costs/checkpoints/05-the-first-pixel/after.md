## Narrower and wider

After a slide of $x$ pixels, the shared part is $w - x$ wide, and the two together are $w + x$ wide. Both are equally high, so the height cancels:

$$
\text{IoU} = 100 \cdot \frac{w - x}{w + x}
$$

![The same slide. The shared part (green) gets narrower, and all that the two cover together (purple) gets wider.](figure:narrower_and_wider)

The top $w - x$ has the slope $-1$, and the bottom $w + x$ has the slope 1. At $x = 0$ both are $w$. Put this into the quotient rule:

$$
100 \cdot \left(\frac{-1}{w} - \frac{w \cdot 1}{w^2}\right) = -\frac{100}{w} - \frac{100}{w} = -\frac{200}{w}
$$

So the top costs $\frac{100}{w}$ points per pixel, and so does the bottom. For your box:

$$
\frac{200}{w} = {{ show.c }} \quad\Longrightarrow\quad w = {{ show.w1 }}
$$

## Cheap on a large box, expensive on a small one

On a box 200 pixels wide, the first pixel costs about 1 point. On a box 20 pixels wide, it costs almost 10. The same small mistake is cheap for a large object and expensive for a small one.

## Only the top

The slip is to count only the top, $\frac{100}{w}$. Then your box would be ${{ show.half }}$ pixels wide, half of what it is. But while the shared part gets narrower, what the two cover gets wider, and that costs just as much.

## Next

A long formula is a few simple ones put together, and its slope is put together from theirs. *Sure and Wrong* is the problem to practise next. There the simple ones are $e^x$ and the logarithm.
