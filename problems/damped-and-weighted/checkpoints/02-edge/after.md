## Your normal flow

Your three gradients are multiples of $n = {{ k2.n_pair }}$:

{% for m in k2.multiples -%}
- pixel {{ m.no }}: ${{ m.g }} = {{ m.kn }}$, so its line is ${{ m.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
Every entry of $A^\top A$ and of $A^\top b$ then holds the same two sums. One is the sum of the squared multiples, ${{ k2.S_work }} = {{ k2.S }}$. The other is ${{ k2.T_work }} = {{ k2.T }}$, each multiple times its $b_i$:

$$
A^\top A = {{ k2.S }}{{ k2.outer | tex }} = {{ k2.N | tex }} \qquad A^\top b = {{ k2.T }}{{ k2.n | tex }} = {{ k2.r | tex }}
$$

Both normal equations say the same thing:

$$
{{ k2.line }}
$$

That is the dashed line in the picture below, the line of all your least-squares flows. The shortest flow on it is a multiple $c\,n$ of the direction across the edge. Put it into the equation: $c\,(n \cdot n) = {{ k2.level }}$, and $n \cdot n = {{ k2.q_work }} = {{ k2.q }}$. So $c = {{ k2.share }}$, and the normal flow is

$$
{{ k2.share }}\,n = {{ k2.normal | tex }}
$$

![Your edge window. The dashed green line holds all the least-squares flows. The green arrow is the normal flow: it meets that line at a right angle. The dot on the arrow is your damped flow. Pixel 1 is blue, pixel 2 orange, pixel 3 teal.](figure:edge_damped)

## Your damped flow

With $\lambda = {{ k2.lam }}$ on the diagonal:

$$
{{ k2.Nd | tex }} f = {{ k2.r | tex }} \qquad f = {{ k2.damped | tex }}
$$

Compare it with the normal flow. It points the same way, across the edge, and it is shorter: ${{ k2.damped_length }}$ pixels long, where the normal flow has ${{ k2.normal_length }}$. Your damped flow is exactly ${{ k2.kept }}$ of the normal flow.

There is a reason for that fraction. Try a flow $c\,n$ in the damped equations. $A^\top A$ turns $n$ into ${{ k2.size }}\,n$, because ${{ k2.S }} \cdot (n \cdot n) = {{ k2.size }}$. So the equations ask for $({{ k2.size }} + {{ k2.lam }})\,c = {{ k2.T }}$, where the plain ones asked for ${{ k2.size }}\,c = {{ k2.T }}$. The data pull with ${{ k2.size }}$, the made-up pixels hold back with ${{ k2.lam }}$, and the flow keeps $\tfrac{ {{ k2.size }} }{ {{ k2.size }} + {{ k2.lam }} } = {{ k2.kept }}$ of its length.

<!-- page -->

## What the made-up pixels decided

Split a flow into its part across the edge and its part along it.

- **Across the edge** the real pixels have something to say, and they outweigh the made-up ones, ${{ k2.size }}$ against ${{ k2.lam }}$. The made-up pixels take ${{ k2.lost }}$ of the flow away.
- **Along the edge** the real pixels say nothing at all. There the made-up pixels decide alone, however small $\lambda$ is, and they say zero.

So damping did not invent a motion along the edge. It chose the answer without one. Make $\lambda$ smaller and smaller, and the damped flow goes to the normal flow. A very small damping is therefore a way to say "of all the least-squares flows, the shortest".

*Lucas–Kanade Flow* answers $(0, 0)$ on a window like yours. That throws away the part across the edge as well, which your pixels measured three times.

## A strong gradient counts more

Your three lines are $n \cdot f = {{ k2.multiples[0].offset }}$, ${{ k2.multiples[1].offset }}$ and ${{ k2.multiples[2].offset }}$. The line of the least-squares flows is $n \cdot f = {{ k2.level }}$. It is not their plain mean, which is ${{ k2.mean }}$.

Remember the last point of checkpoint 1: scaling a row by $s$ gives it the weight $s^2$. The row of pixel $i$ is $k_i$ times the row $n$. So least squares takes the three lines with the weights $k_i^2$: {% for m in k2.multiples %}${{ m.weight }}${{ ", " if not loop.last else "" }}{% endfor %}. A pixel with a strong gradient counts more, without anyone having asked for it. That is reasonable: where the brightness changes fast, a small motion is easy to measure.

## Two slips to avoid

- **Solve first, shrink afterwards.** It is tempting to divide the normal flow by $1 + \lambda = {{ k2.one_plus }}$. That gives {{ k2.shrunk_flow }}, far too short. The $\lambda$ is added to $A^\top A$, so what it does depends on how large $A^\top A$ is: here it is ${{ k2.lam }}$ against ${{ k2.size }}$, not against 1. Dividing by $1 + \lambda$ would be right if $A^\top A$ were the identity.
- **$\lambda$ squared.** The made-up pixels have the weight $\lambda$. Written as scaled rows, they are $\sqrt{\lambda}\,(1, 0)$ and $\sqrt{\lambda}\,(0, 1)$. Scale them by $\lambda$ itself, and the diagonal gets $\lambda^2 = {{ k2.lam_squared }}$: the flow would be {{ k2.squared_flow }}.

## Next

On an edge, damping filled the direction that the data could not see. It also made the part across the edge shorter. What does it do to a window where the data see every direction? Go back to the window of checkpoint 1.
