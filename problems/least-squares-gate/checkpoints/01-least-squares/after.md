## A compromise between three pixels

![Your flow is the green dot. It lies on none of the three lines. Each purple bar is the shortest way from the dot to a line. A very short bar can hide under the dot.](figure:first_fit)

No flow suits all three pixels. The one that suits them best together solves the normal equations $A^\top A\,f = A^\top b$:

$$
{{ k1.N | tex }} f = {{ k1.r | tex }} \qquad f = {{ k1.flow | tex }}
$$

It leaves something over at every pixel:

$$
e = b - A\,f = {{ k1.b | tex }} - {{ k1.fit | tex }} = {{ k1.e | tex }}
$$

The squares of these leftovers add up to ${{ k1.sse_work }} = {{ k1.sse }}$. No other flow gets a smaller sum.

The slip here is to look for the point nearest to the three lines. A leftover is not the length of a purple bar. It is that length times the length of the pixel's gradient, so a pixel with a long gradient counts for more.

If this checkpoint was harder than it should be, the practice problem for it is *The Line Nobody Is On*.

## Next

The same fit, seen from the side of $b$: what a flow can explain, and what it cannot.
