## Across the edge the data speak, along it they are silent

Your three gradients are multiples of one direction across the edge, $n = {{ k2.n_pair }}$. So $n$ is all that $A^\top A$ and $A^\top b$ are made of, and ${{ k2.S }}$ is the sum of the squared multiples:

$$
A^\top A = {{ k2.S }}{{ k2.outer | tex }} = {{ k2.N | tex }} \qquad A^\top b = {{ k2.T }}{{ k2.n | tex }} = {{ k2.r | tex }}
$$

Both normal equations say ${{ k2.line }}$. The shortest flow on this line is a multiple $c\,n$. Put it in: $c\,(n \cdot n) = {{ k2.level }}$ with $n \cdot n = {{ k2.q }}$, so $c = {{ k2.share }}$. The normal flow, and the damped flow with $\lambda = {{ k2.lam }}$ on the diagonal, are

$$
\text{normal: } {{ k2.normal | tex }} \qquad \text{damped: } {{ k2.damped | tex }}
$$

![Your edge window. The dashed green line holds all the least-squares flows. The green arrow is the normal flow: it meets that line at a right angle. The dot on the arrow is your damped flow.](figure:edge_damped)

## What the made-up pixels decided

**Along the edge** the real pixels say nothing. There the made-up pixels decide alone, however small $\lambda$ is, and they say zero. So your damped flow has no part along the edge, just like the normal flow. Make $\lambda$ smaller and smaller, and the damped flow goes to the normal flow.

**Across the edge** both have something to say. Put a flow $c\,n$ into the plain and into the damped system, and one equation for $c$ remains:

$$
\text{plain: } {{ k2.size }}\,c = {{ k2.T }} \qquad \text{damped: } ({{ k2.size }} + {{ k2.lam }})\,c = {{ k2.T }}
$$

The data pull with ${{ k2.size }}$, which is ${{ k2.S }}\,(n \cdot n)$, and the made-up pixels hold back with ${{ k2.lam }}$. So the damped flow keeps ${{ k2.kept }}$ of the normal flow.

The slip is to solve first and shrink afterwards. The normal flow divided by $1 + \lambda = {{ k2.one_plus }}$ is {{ k2.shrunk_flow }}, far too short: $\lambda$ has to be compared with ${{ k2.size }}$, not with 1.

*Lucas–Kanade Flow* answers $(0, 0)$ on a window like yours. That throws away the part across the edge as well, which your pixels did measure.

## Next

On an edge, damping filled the direction that the data could not see. It also made the part across the edge shorter. What does it do to a window where the data see every direction?
