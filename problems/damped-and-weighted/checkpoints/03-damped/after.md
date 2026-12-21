## Your damped flow

With $\lambda = {{ k3.lam }}$ on the diagonal:

$$
{{ k3.Nd | tex }} f = {{ k3.r0 | tex }} \qquad f = {{ k3.damped | tex }}
$$

The leftovers $e = b - A\,f$ of the two flows, pixel by pixel:

$$
\text{plain: } {{ k3.left_plain | tex }} \qquad \text{damped: } {{ k3.left_damped | tex }}
$$

The sums of their squares, first of the plain flow, then of the damped one:

$$
{{ k3.sse_plain_work }} = {{ k3.sse_plain }}{% if not k3.sse_plain_whole %} \approx {{ k3.sse_plain_about }}{% endif %}
$$

$$
{{ k3.sse_damped_work }} = {{ k3.sse_damped }}{% if not k3.sse_damped_whole %} \approx {{ k3.sse_damped_about }}{% endif %}
$$

The fit got worse, as it had to. No flow has a smaller sum than the plain one.

The damped flow is best by another measure, the one it was made for: the squared leftovers plus $\lambda\,(u^2 + v^2)$. Your damped flow has ${{ k3.sse_damped }} + {{ k3.penalty }} = {{ k3.with_penalty }}$ there. The plain flow has ${{ k3.plain_total }}$, because it is longer.

![Your window. The ring is the plain flow, $\lambda = 0$. The green path shows the damped flow as $\lambda$ grows: it ends at the origin. The dot is your flow. The red dot is the plain flow divided by $1 + \lambda$: it lies on the dashed straight line to the origin, and it is not your flow.](figure:corner_damped)

## Not a plain shrink

Look at the path in the picture. It is not the straight line from the plain flow to the origin. The damped flow does not only get shorter. It also turns.

A window does not see every direction equally well. Your three gradients say more about one direction than about the direction at a right angle to it. Damping takes a smaller share of the part of the flow that the window sees well, and a larger share of the part that it sees badly. Your edge window was the extreme case: one direction seen, the other not at all.

So "solve, then divide by $1 + \lambda$" is wrong here too. It gives {{ k3.shrunk_flow }}, the red dot, not ${{ k3.damped_pair }}$. And it fits worse than your damped flow: its sum of squares is about ${{ k3.shrunk_sse_about }}$.

<!-- page -->

## What you get for the worse fit

Take pixel {{ k3.noisy_no }}, the one whose noise moves the plain flow most. Suppose its $I_t$ had been measured 1 smaller, so that its $b$ is 1 larger. One brightness step is a small error for a camera. How far does the answer move?

- The plain flow moves by ${{ k3.move_plain }}$: about ${{ k3.move_plain_length }}$ pixels.
- The damped flow moves by ${{ k3.move_damped }}$: about ${{ k3.move_damped_length }}$ pixels.

The damped flow is the steadier of the two. This holds for every pixel and every window: the made-up pixels never have noise, and they always pull the same way.

That is the trade of damping. You give up some fit to the data you have, and you get an answer that depends less on the noise in them. Statistics calls it trading bias for variance. In machine learning the same $\lambda$ is called weight decay.

## How large should $\lambda$ be?

Compare it with the numbers on the diagonal of $A^\top A$, here ${{ k3.diagonal }}$. They say how hard the real pixels pull. A $\lambda$ far below them changes almost nothing. A $\lambda$ far above them leaves almost no flow.

This is also why one $\lambda$ does not suit every window: a $\lambda$ that is small for a window with strong gradients is large for a window with weak ones. The Levenberg–Marquardt method, which solves many fitting problems in vision, changes its $\lambda$ as it goes: larger after a step that made things worse, smaller after a step that helped.

## Two slips to avoid

- **$\lambda$ in every entry.** $\lambda I$ adds to the diagonal only. Adding $\lambda$ to all four entries of $A^\top A$ is the fit of another made-up pixel, one with the gradient $(1, 1)$, which sees a single direction.
- **The price counted as a leftover.** The sum that the checkpoint asked for holds the three real pixels only. With $\lambda\,(u^2 + v^2)$ added it is ${{ k3.with_penalty }}$, the number that the damped flow makes smallest. It does not say how well the flow fits the frame.

## Next

So far the made-up pixels said "nothing moves". A tracker usually knows more than that.
