## What is left stands at a right angle

![Left: your $a_2$ split by move 2 into its part along $q_1$ (purple) and what is left, $u_2$ (green). A long $a_1$ runs on past the edge. Right: $q_1$ and $q_2$, much larger, on the circle of radius 1.](figure:plane_steps)

Your $a_1$ has length ${{ k1.t11 }}$, and $q_1 \cdot a_2 = {{ k1.dots }} = {{ k1.t12 }}$. What is left of $a_2$ has length ${{ k1.t22 }}$. So the three moves give

$$
q_1 = {{ k1.q1 | tex }} \qquad u_2 = a_2 {{ k1.less }} = {{ k1.u2 | tex }} \qquad q_2 = {{ k1.q2 | tex }}
$$

Why is $u_2$ at a right angle to $q_1$? Take the dot product:

$$
q_1 \cdot u_2 = q_1 \cdot a_2 - (q_1 \cdot a_2)\,(q_1 \cdot q_1) = 0
$$

This works because $q_1 \cdot q_1 = 1$, and that is why move 1 comes first. Once $q_1$ has length 1, the part along it is $(q_1 \cdot a_2)\,q_1$, with nothing to divide by.

The common slip is to use $a_1$ in move 2 and still not divide. With your numbers that takes away ${{ k1.a1a2 }}\,a_1 = {{ k1.too_much }}$. This is ${{ k1.n1 }}$ times too much, and what is left is not at a right angle to $a_1$.

The two arrows are not treated alike: the first keeps its direction, and the second is bent. Start with $a_2$, and you get another frame. So put first the arrow that you trust more.

## Next

The same three moves work in space. Next you run them on the six numbers of a pose network.
