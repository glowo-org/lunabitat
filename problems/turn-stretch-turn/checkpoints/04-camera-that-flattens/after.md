## The small side is enough

$P^\top P$ has three rows, and $P P^\top$ only two. The page after checkpoint 3 showed that both hold the squared singular values, and that $P P^\top$ has the $u$'s, the directions on the output side, as its eigenvectors:

$$
P P^\top = {{ c_PPt | tex }}, \qquad {{ c_poly }} = 0, \qquad \sigma_1 = {{ c_s1 }}, \quad \sigma_2 = {{ c_s2 }}
$$

Its eigenvector for ${{ c_l1 }}$ is $u_1$, along $({{ c_u1 | join(', ') }})$: the direction of the longest drawing.

$P^\top P$ has the same two eigenvalues and a third one, 0. Its eigenvector for 0 lies along the line of sight, the line that $P$ sends to $(0, 0)$. That line stands at a right angle to both rows of $P$, so their [cross product](concept:cross-product) finds it:

$$
{{ c_r1 | tex }} \times {{ c_r2 | tex }} = {{ c_cross | tex }}, \qquad P {{ c_look | tex }} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
$$

So $P$ is turn, stretch, turn as well. Call the direction of that line $v_3$. Turn space until $v_3$ is the third axis. Stretch the first axis by $\sigma_1$ and the second by $\sigma_2$, and drop the third. Then turn the image:

$$
P = U\,\Sigma\,V^\top, \qquad \Sigma = {{ c_Sigma | tex }}
$$

![Left: space, seen from the side on which the camera stands: the line $v_3$ that it looks along, and the circle of unit steps at a right angle to that line, with $v_1$ (green) and $v_2$ (purple). Right: the image. The circle is drawn as the edge of the ellipse, $v_1$ and $v_2$ as its half-axes, and $v_3$ as the black point. The three faint arrows are the columns of $P$.](figure:flattened)

A real camera with square pixels, far from the object, has $\sigma_1 = \sigma_2$: it draws a ball as a round disc.

## The slip

The longest column is not the longest drawing. {% if c_longest | length == 1 %}Your longest drawn axis is $P e_{{ c_longest[0] }} = ({{ c_longest_cols[0] | join(', ') }})$, with the length ${{ c_longest_len }}${% else %}Your two longest drawn axes, $P e_{{ c_longest[0] }}$ and $P e_{{ c_longest[1] }}$, both have the length ${{ c_longest_len }}${% endif %}. A step along $v_1$ is drawn longer, with $\sigma_1 = {{ c_s1 }}$, and no axis of your scene points that way.

## What to practise next

Every matrix is a turn, a stretch along the axes, and a turn, one of the turns perhaps with a flip. The singular values say how much it stretches, the $v$'s where, and the $u$'s where that ends up. The three steps can also be written as a sum, with one simple matrix for each singular value and the largest first. *A Few Layers Are Enough* starts from that sum, and keeps only its first terms.
