## An average with weights

There are many tables like yours. Here is one more, also made up, with {{ one.all }} pages for each program:

![Each box is the test of one program. A column is as wide as its kind of page is frequent in the test, and coloured as high as the share that the program got right.](figure:fooled)

First compare the heights. On printed pages, A has {{ A[0] }}% and B has {{ B[0] }}%. On handwritten pages, A has {{ A[1] }}% and B has {{ B[1] }}%. So A is better twice.

Now compare the widths. Handwritten pages are harder for both programs, and A was tested on {{ one.many }} of them and only {{ one.few }} printed pages. For B it was the other way round. The report sees only how much of each box is coloured, and that is more for B.

Take the overall share of A, and split it into the two kinds:

$$
\frac{ {{- one.a_right[0] }} + {{ one.a_right[1] -}} }{ {{- one.all -}} } = {{ one.light }} \cdot {{ one.a1 }} + {{ one.heavy }} \cdot {{ one.a2 }} = {{ one.a }}
$$

This is an **average with weights**. The shares {{ one.a1 }} and {{ one.a2 }} say how good A is. The weights {{ one.light }} and {{ one.heavy }} say how much of the test each kind makes up, and together they are 1. The weights say nothing about A: the team chose them when it picked the pages. But the number in the report depends on them too.

A plain mean gives both kinds the weight one half, and that is right only for a test with equally many pages of both kinds.

When one of two is better on every part and still worse on the whole, people speak of **Simpson's paradox**. It happens outside of exercises too. A study of 1986 compared treatments for kidney stones. Take two of them. One worked more often than the other on small stones, and also on large ones. But over all patients it worked less often, because most of its patients had large stones, which are harder to treat.

## Next

With these two programs, the weights decide which one the report names. How much handwriting must the test of A have before the report names B?
