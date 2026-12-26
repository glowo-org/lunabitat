## The pot tells you when

Both factors change with $t$, so you need the product rule, and the chain rule for $e^{-t/{{ n }}}$:

$$
V'(t) = {{ r }}\,e^{-t/{{ n }}} - ({{ c }} + {{ r }}\,t) \cdot \frac{1}{ {{- n -}} }\,e^{-t/{{ n }}} = \left({{ r }} - \frac{ {{- c }} + {{ r }}\,t}{ {{- n -}} }\right) e^{-t/{{ n }}}
$$

An exponential is never 0, so the bracket must be 0. Read it as what waiting does at this moment, per second: {{ r }} coins fall in, and all the coins in the pot lose $\frac{1}{ {{- n -}} }$ of their worth. The two are equal when

$$
{{ c }} + {{ r }}\,t = {{ n }} \cdot {{ r }} = {{ show.full }}
$$

So wait until there are {{ show.full }} coins in the pot. That is at $t = {{ show.t4 }}$, and then the pot is worth

$$
{{ show.full }} \cdot e^{-{{ show.t4 }}/{{ n }}} \approx {{ show.V }}
$$

With fewer coins in the pot, waiting brings more than it costs. With more coins, it costs more than it brings. So no other moment is better.

Programs usually count time in steps, and write the discount as $\gamma^t$. It is the same thing: with one step per second, $\gamma = e^{-1/{{ n }}} \approx {{ show.gamma }}$ here.

## When not to wait at all

The number {{ show.full }} does not depend on the start. So a pot that has {{ show.full }} coins at the start, or more, is already at the point where waiting costs more than it brings. Its worth only falls, and its best moment is the start.

![Blue: the worth of your pot. Teal: the coins in it, until there are {{ show.full }}. At that moment the blue curve is highest. Purple: the worth of a pot that starts with {{ show.full }} coins.](figure:two_pots)

## Do not forget the start

The slip is to answer $t = {{ n }}$. That is the best moment for a pot that is empty at the start. Yours has {{ c }} coins already, so it holds {{ show.full }} coins earlier.

## Next

At the best moment, one more step brings as much as it costs, and the slope is 0. But a slope of 0 is found at the worst moment too, and the best one may be the start or the end. So look at the signs, and compare.

*How Far a Line Holds* is the problem to practise next. It puts a line, and then a parabola, in the place of a curve, and asks how far you can trust them.
