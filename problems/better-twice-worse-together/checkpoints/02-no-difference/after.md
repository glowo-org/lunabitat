## The overall share moves along a line

The test of B is fixed, so its overall share is one number:

$$
{{ two.not_h }} \cdot {{ one.b1 }} + {{ two.h }} \cdot {{ one.b2 }} = {{ two.s }}
$$

For the test of A, write $m$ for the mix. The part $m$ of its pages is handwritten, so the rest, $1 - m$, is printed. These are the two weights:

$$
(1 - m) \cdot {{ one.a1 }} + m \cdot {{ one.a2 }} = {{ one.a1 }} - {{ two.drop }}\,m
$$

![The overall share of A for every mix of its test (blue), and the overall share of B (orange). At the green point they are equal.](figure:overall_by_mix)

Follow the blue line from the left. With only printed pages, the overall share of A is {{ one.a1 }}, its share on them. With only handwritten pages it is {{ one.a2 }}. Between these two ends it falls evenly, by {{ two.drop }} in all. An average with weights always lies between the numbers that it averages, and the weights decide where.

To reach B, the blue line has to fall from {{ one.a1 }} to {{ two.s }}, which is {{ two.fall }}:

$$
m = \frac{ {{- two.fall -}} }{ {{- two.drop -}} } = {{ two.mix }} {{ two.mix_is }}
$$

With more handwriting than this, the report names B. A has not become worse: at every point of the blue line it reads both kinds of pages as well as before.

## Which kind is it?

The slip is to answer ${{ two.other }}$. That is the weight of the printed pages. To check an answer, put it back into the test: with ${{ two.other }}$ of the pages handwritten, the overall share of A would be {{ two.other_a }}, and not {{ two.s }}.

## Next

You have seen that the team of A can choose what its number says. What should the office look at?
