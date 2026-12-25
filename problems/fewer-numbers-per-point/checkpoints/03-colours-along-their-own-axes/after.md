## One dot product for each axis

The three axes have the length 1 and stand at right angles. So the dot product of $x - \mu = c_1 q_1 + c_2 q_2 + c_3 q_3$ with $q_1$ leaves $c_1$ alone, and each coordinate is a score, as in checkpoint 2:

$$
c_i = q_i \cdot (x - \mu)
$$

With the three axes as the columns of a matrix $Q$, this is $c = Q^\top (x - \mu)$: the transpose, and no inverse to compute, because $Q^\top Q = I$. For your pixel:

$$
x - \mu = {{ three.v | tex }} \qquad c = \frac{1}{ {{ colour.den }} } {{ three.dots | tex }} = {{ three.c | tex }}
$$

## The step

The variance of the cloud along $q_1$ is $\lambda_1 = {{ colour.lams[0] }}$, so its standard deviation there is $\sqrt{ {{ colour.lams[0] }} } = {{ three.sd }}$. Your step is ${{ three.alpha }} \cdot {{ three.sd }} = {{ three.signed }}$ times $q_1$:

$$
x + {{ three.alpha_paren }} \cdot {{ three.sd }}\; q_1 = {{ colour.x | tex }} + {{ three.step | tex }} = {{ three.moved | tex }}
$$

In the axes of the photo only the first coordinate has changed, from ${{ three.c[0] }}$ to ${{ three.c_new }}$.

![Your pixel, the step, and the pixel after the step. The square beside the bars shows the colour.](figure:step_along_first)

## What the photo chose

Look at $q_1$: its three entries are positive. A step along it makes red, green and blue all larger, or all smaller, so the pixel gets brighter or darker. Its colour may turn too, because the three entries are not equal. This axis holds ${{ colour.lams[0] }}$ of the total variance ${{ three.total }}$, about ${{ three.percent }}\%$.

The other two stand at a right angle to it, so each has entries of both signs: a step along them raises one channel and lowers another. They mostly change the colour.

In *Same Map, Other Axes* such axes were given: one for brightness and two for colour. Here they come from the pixels of the photo.

AlexNet, the network that won the ImageNet contest of 2012, was trained with steps like this. For every training photo it drew three small random numbers, and moved all the pixels of the photo along the three principal directions of the colours of its training set. Its paper multiplies each random number by $\lambda_i$ itself, and not by $\sqrt{\lambda_i}$. So there the number does not count standard deviations.

## The slip

Here $\alpha$ counts standard deviations, and $\lambda_1$ is a variance, the square of one. A step of ${{ three.alpha }} \cdot \lambda_1$ times $q_1$ would be ${{ three.sd }}$ times too long. It would move your pixel by $({{ three.far | join(', ') }})$, to $({{ three.far_pixel | join(', ') }})$, which no screen can show.

## Next

So far every point was a colour. A point can also be a place.
