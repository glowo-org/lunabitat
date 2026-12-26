## What an answer says about its question

![All questions, twice. Purple: they have leaked. Left: sorted into leaked and clean. Right: sorted by what B has answered. The dashed line is the share of leaked questions in the whole test.](figure:sorted_twice)

B gets questions of both kinds right, so two paths lead to a right answer. Divide the path through a leak by both together:

$$
P(\text{leaked} \mid \text{B right}) = \frac{ {{- three.a }} \cdot {{ three.h -}} }{ {{- three.a }} \cdot {{ three.h }} + {{ three.not_a }} \cdot {{ three.c -}} } = \frac{ {{- three.right_leaked -}} }{ {{- three.right -}} } {{ three.good_is }}
$$

It is the same for a wrong answer:

$$
P(\text{leaked} \mid \text{B wrong}) = \frac{ {{- three.a }} \cdot {{ three.not_h -}} }{ {{- three.a }} \cdot {{ three.not_h }} + {{ three.not_a }} \cdot {{ three.not_c -}} } = \frac{ {{- three.wrong_leaked -}} }{ {{- three.wrong -}} } {{ three.bad_is }}
$$

Before you saw the answer, the probability of a leak was {{ three.a }}. A right answer raises it, because B is right more often on leaked questions. A wrong answer lowers it. So a right answer does not prove that B can work it out: B may only remember it.

The slip here is to answer {{ three.h }} for a right answer. That is how often B is right when the question has leaked. You were asked for the other direction: how often the question has leaked when B is right.

If this checkpoint was harder than it should be, the practice problem for it is *What a Flag Is Worth*.

## Next

The same test once more, and both models at once.
