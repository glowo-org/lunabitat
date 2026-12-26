## One power on each side of 1

Let the box have the area $A$. Every side of the object is $s$ times as long, so the object has the area $s^2 A$.

A smaller object lies inside the box. Then it is all that the two share, and the box is all that they cover. A larger object has the box inside it, and the two areas change places:

$$
s < 1: \ \frac{s^2 A}{A} = s^2 \qquad\qquad s > 1: \ \frac{A}{s^2 A} = \frac{1}{s^2} = s^{-2}
$$

So you need the rule twice, with $n = 2$ and with $n = -2$:

$$
2s = 2 \cdot {{ s0 }} = {{ show.shrunk }} \qquad\qquad {-2}\,s^{-3} = -\frac{2}{ {{- g -}} ^3} {{ show.grown }}
$$

For the last question, go backwards. The slope $-\frac{2}{s^3}$ is $-{{ show.k }}$ when $s^3 = {{ show.cube }}$, and so $s = {{ show.s1 }}$.

![The IoU at every size $s$, and its slope at your three sizes. It falls fastest right after $s = 1$.](figure:both_sides_of_one)

## Where the rule comes from

Take $s^3$ and a step $h$. Then $(s + h)^3$ is three brackets multiplied. Take $s$ from all three, and you get $s^3$, the old value. Take $h$ from one bracket and $s$ from the two others: there are three ways to do that, so you get $3\,s^2 h$. Every other term has at least two factors $h$. Divide by $h$, let it shrink, and only $3\,s^2$ is left.

With $n$ brackets it is $n\,s^{n-1}$. The rule also holds for a negative $n$, and for a fraction. Check your negative one with a small step: from $s = {{ g }}$ to ${{ show.g_next }}$ the IoU falls by ${{ show.fall }}$. Divided by $0.001$, that is a slope of about ${{ show.check }}$, close to your ${{ show.grown_short }}$.

## One less than $-2$

The slip is to write $-2\,s^{-1}$. But one less than $-2$ is $-3$.

## Next

Here all sides grew together, by the same number $s$. When the object slides away, the two sides of the shared part get shorter, each at a speed of its own.
