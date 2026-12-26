## None, and at least one

![Left: your test, one square for {% if mode == "percent" %}1% of the questions{% else %}each question{% endif %}. Purple: it has leaked. A dot: it is hard. Right: all questions with their follow-ups. Purple: at least one of the two has leaked. Green: on the left neither, on the right no leak.](figure:none_is_green)

A question can have leaked, and it can be hard. Add the leaked questions and the hard ones. The questions that are both, {{ one.both }}, are now in the sum twice, so take them out once:

$$
{{ one.leaked }} + {{ one.hard }} - {{ one.both }} = {{ one.marked }} \qquad\quad {{ one.all }} - {{ one.marked }} = {{ one.rest }}{% if mode != "percent" %} \qquad\quad \frac{ {{- one.rest -}} }{ {{- n -}} } = {{ one.neither }}{% endif %}
$$

For a question and its follow-up, begin with "none", because only one path leads to it: the question is clean, and then its follow-up has not leaked either.

$$
{{ one.not_a }} \cdot {{ one.not_m }} = {{ one.none }} \qquad\quad 1 - {{ one.none }} = {{ one.some }}
$$

**"None" and "at least one" always make 1 together.** So find the one that is easier, and take it away from 1.

What does this mean for the makers? If they throw out every question that has leaked, or whose follow-up has leaked, they lose {{ one.some_pct }} of the test, and not only {{ one.a_pct }}.

The slip here is to stop at {{ one.leaked }} + {{ one.hard }}, where the questions that are both count twice. That gives {{ one.twice }} for the first answer.

If this checkpoint was harder than it should be, the practice problem for it is *One Token at a Time*.

## Next

The same test, and the first model that takes it.
