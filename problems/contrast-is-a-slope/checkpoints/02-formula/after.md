## Keep the step as a letter

One calculation covers every step. Leave $h$ as a letter. At the grey ${{ x0 }} + h$, the bracket $1 - x$ becomes

$$
1 - ({{ x0 }} + h) = {{ show.rest }} - h
$$

and the formula gives

$$
f({{ x0 }} + h) = {{ show.at_step }}
$$

First multiply out the last two brackets alone:

$$
({{ x0 }} + h)({{ show.rest }} - h) = {{ show.product }}
$$

Then put this in, and collect the terms:

$$
f({{ x0 }} + h) = {{ show.f0 }} + {{ show.m }}\,h {{ show.minus_a }}h^2
$$

The first number is $f({{ x0 }})$. Take it away, and divide by the step:

$$
\frac{f({{ x0 }} + h) - f({{ x0 }})}{h} = \frac{ {{ show.m }}\,h {{ show.minus_a }}h^2 }{h} = {{ show.m }} {{ show.minus_a }}h
$$

With $h = 0.1$ this is ${{ show.q1 }}$, and with $h = 0.01$ it is ${{ show.q2 }}$. The smaller the step, the less is left of the last term. So the slope settles on

$$
f'({{ x0 }}) = {{ show.m }}
$$

## Close up, the curve is straight

![Your curve (blue) at $x_0 = {{ x0 }}$, ten times larger from one picture to the next, and the straight line of slope ${{ show.m }}$ through the same point (green). The gray point is one step away.](figure:zooms)

In the last picture you can hardly tell the curve from the green line. That is why one number is enough: for greys that lie close together, the curve does what a straight line does.

## Divide first

The slip is to put $h = 0$ at the start. Then nothing changes in the photo, nothing changes on the screen, and $\frac{0}{0}$ says nothing. The two changes both shrink to 0, but one divided by the other does not. So divide first, and let $h$ shrink after that.

## Next

Near one grey, your curve is almost a straight line. Which line is it?
