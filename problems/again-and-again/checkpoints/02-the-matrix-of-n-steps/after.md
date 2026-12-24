{%- set s = st -%}
## n steps are two powers

$\lambda^2 - {{ s.trace }}\,\lambda + {{ s.det }} = 0$ gives $S$ the eigenvalues ${{ s.l1 }}$ and ${{ s.l2 }}$. Their eigenvectors are the columns of $V$, and the eigenvalues stand on the diagonal of $\Lambda$:

$$
V = {{ s.V | tex }} \qquad \Lambda = {{ s.L | tex }} \qquad S = V \Lambda V^{-1}
$$

Read $S$ from the right: $V^{-1}$ leads into the eigenbasis, $\Lambda$ multiplies each coordinate by its eigenvalue, and $V$ leads back. This is the $P D P^{-1}$ of *Same Map, Other Axes*. Now take two steps:

$$
S^2 = V \Lambda V^{-1}\, V \Lambda V^{-1} = V \Lambda^2 V^{-1}
$$

The $V^{-1} V$ in the middle is the identity. It goes away in every further step too, so

$$
S^{ {{ s.n }} } = V \Lambda^{ {{ s.n }} } V^{-1} = {{ s.V | tex }} {{ s.powers | tex }} {{ s.Vinv | tex }}
$$

$$
S^{ {{ s.n }} } = {{ s.formula | tex }} \approx {{ s.decimal | tex }}
$$

The number of steps appears only as the power of two numbers: $S^{100}$ is no more work than $S^{ {{ s.n }} }$.

![The object of the brief up to frame {{ s.n }}. The top left entry of $S^{ {{ s.n }} }$ says where it is then: at ${{ s.start }} \cdot {{ s.decimal[0][0] }} \approx {{ s.offset_n }}$ pixels from the middle.](figure:pulled_back)

## The long run

For your camera both powers die out, so every state ends at $(0, 0)$. The power of the smaller eigenvalue dies out faster. So in the long run, every frame multiplies the state of the object above by about ${{ s.l1 }}$: the larger eigenvalue decides.

## Not entry by entry

The slip is to raise every entry of $S$ to the power {{ s.n }}. The two 1s of the top row would stay 1, and your $S^{ {{ s.n }} }$ has ${{ s.decimal[0][0] }}$ and ${{ s.decimal[0][1] }}$ there. Entry by entry works for a diagonal matrix, such as $\Lambda$, but not for $S$.

## Next

The same idea works on an image: a blur, pass after pass.
