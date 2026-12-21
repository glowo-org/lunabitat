## What the result shows

The least-squares flow solves the normal equations $A^\top A\,f = A^\top b$. For your window and frame 1:

$$
{{ k1.N | tex }} f = {{ k1.r | tex }} \qquad f = {{ k1.flow | tex }}
$$

![Your flow in the plane of flows: the green arrow from the origin, ending at the green dot. The dot lies on none of the three lines. Each purple bar is the shortest way from the dot to a line. A very short bar can hide under the dot.](figure:first_fit)

Look at the picture. Every pixel wants the flow on its own line, and the three lines do not meet. Your flow lies inside the triangle that they form. It is the point that fits the three pixels best when they are taken together.

The leftovers say how far the flow still is from what each pixel measured:

$$
e = b - A\,f = {{ k1.b | tex }} - {{ k1.fit | tex }} = {{ k1.e | tex }}
$$

In the picture, the leftover of a pixel is its purple bar: the length of the bar, times the length of the gradient of that pixel. A pixel with a long gradient counts for more: the same distance from its line gives a larger leftover. So least squares tends to keep the flow closer to the line of such a pixel.

The squares of the leftovers add up to ${{ k1.sse_work }} = {{ k1.sse }}$. No other flow gets a smaller sum.

Here is a check that is worth making every time. The leftover vector is orthogonal to both columns of $A$:

$$
{{ k1.check1 }} = 0 \qquad {{ k1.check2 }} = 0
$$

That is what the normal equations say, read as $A^\top e = 0$. The next checkpoint starts from it.

If this checkpoint was harder than it should be, the practice problem for it is *The Line Nobody Is On*.

## Next

The same fit, seen from the side of $b$: what a flow can explain, and what it cannot.
