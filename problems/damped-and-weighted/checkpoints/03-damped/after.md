## A worse fit, a steadier answer

With $\lambda = {{ k3.lam }}$ on the diagonal, your window gives

$$
{{ k3.Nd | tex }} f = {{ k3.r0 | tex }} \qquad f = {{ k3.damped | tex }}
$$

The leftovers of the two flows, pixel by pixel, and the sums of their squares, the plain flow first:

$$
\text{plain: } {{ k3.left_plain | tex }} \qquad \text{damped: } {{ k3.left_damped | tex }}
$$

$$
{{ k3.sse_plain_work }} = {{ k3.sse_plain }}{% if not k3.sse_plain_whole %} \approx {{ k3.sse_plain_about }}{% endif %}
$$

$$
{{ k3.sse_damped_work }} = {{ k3.sse_damped }}{% if not k3.sse_damped_whole %} \approx {{ k3.sse_damped_about }}{% endif %}
$$

The fit got worse, as it had to. What do you get for it?

Suppose the $I_t$ of pixel {{ k3.noisy_no }} had been measured 1 smaller, a small error for a camera. Then its $b$ is 1 larger, and both flows move:

- the plain flow by ${{ k3.move_plain }}$, about ${{ k3.move_plain_length }}$ pixels;
- the damped flow by ${{ k3.move_damped }}$, about ${{ k3.move_damped_length }}$ pixels.

The damped flow is the steadier of the two. This holds for every pixel and every window, because the made-up pixels have no noise and always pull the same way. That is the trade of damping: you give up some fit to the data you have, and your answer depends less on the noise in them.

## Where the damping acts most

![Your window. The ring is the plain flow, $\lambda = 0$, and the dot is your flow. The green path shows the damped flow as $\lambda$ grows: it ends at the origin. The dashed line is the straight way there.](figure:corner_damped)

The path is not the straight line to the origin. Your three gradients say more about one direction than about the direction at a right angle to it. Damping takes a smaller share of the part of the flow that the window sees well, and a larger share of the part that it sees badly. That second part is also the one that noise moves most, so damping acts where it is needed. Your edge window was the extreme case: one direction seen, the other not at all.

## Next

So far the made-up pixels said "nothing moves". A tracker usually knows more than that.
