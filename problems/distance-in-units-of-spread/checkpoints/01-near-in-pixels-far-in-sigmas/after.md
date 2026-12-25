## The factor comes out squared

Say the half-axes must become $t$ times as long before the ellipse reaches $p$. Then a step $t$ times shorter, $(p - \mu) / t$, ends on the ellipse itself. Put it into the equation of the ellipse. The step stands there twice, so $t$ comes out squared:

$$
\frac{(p - \mu)^\top C^{-1} (p - \mu)}{t^2} = 1 \qquad \text{so} \qquad d_M(p)^2 = (p - \mu)^\top C^{-1} (p - \mu)
$$

$C$ is large where the cloud is wide, and its inverse is small there: a step along the cloud counts for little.

## Your two detections

$$
C^{-1} = {{ sh.inv }} \qquad a - \mu = {{ sh.off_a }} \qquad b - \mu = {{ sh.off_b }}
$$

$$
d_M(a)^2 = {{ sh.sum_a }} = {{ sh.m2_a }}
$$

$$
d_M(b)^2 = {{ sh.sum_b }} = {{ sh.m2_b }}
$$

![Left: the circles around $\mu$ through $a$ (blue) and through $b$ (orange). Right: the ellipse of your cloud (green), blown up until it passes through $b$, and further until it passes through $a$. The dashed ellipse is the gate of the text below.](figure:two_rulers)

In pixels $a$ is nearer: ${{ sh.px_a }}$ pixels from $\mu$, against ${{ sh.px_b }}$ for $b$. In sigmas it is the other way round: $b$ is ${{ sh.sig_b }}$ sigmas from the cloud, and $a$ is ${{ sh.sig_a }}$. The growing ellipse reaches $b$ first.

## What a tracker does with it

DeepSORT, a well-known tracker, lets a detection into a track only through a **gate**. For a position, two numbers, the gate is $d_M^2 < {{ sh.gate }}$. If the cloud has the bell shape of a Gaussian, the right person passes it 95 times in 100. (DeepSORT compares the shape and the height of the box as well, four numbers, and its gate is 9.49.)

Your $b$ passes, with ${{ sh.m2_b_dec }}$. Your $a$ does not, with ${{ sh.m2_a_dec }}$, although it is nearer in pixels. So the track takes $b$.

## The slip

The slip is to divide each coordinate by its own variance, from the diagonal of $C$, and to add. For $p = (x, y)$:

$$
\frac{(x - \mu_x)^2}{ {{ C[0][0] }} } + \frac{(y - \mu_y)^2}{ {{ C[1][1] }} }
$$

For your $a$ this gives ${{ sh.only_a }}$ in place of ${{ sh.m2_a_dec }}$, and for your $b$ it gives ${{ sh.only_b }}$ in place of ${{ sh.m2_b_dec }}$. It is right in the example of the brief, where $C$ is diagonal. Your cloud lies at a slant, and only the ${{ C[0][1] }}$ beside the diagonal knows that. The inverse uses it.

## Next

Here the ellipse was the ruler. Next you keep the plain ruler and change the picture: you move every position so that the cloud becomes round.
