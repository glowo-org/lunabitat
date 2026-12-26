## Two scores behind one

![Your test, cut into the leaked and the clean questions. Blue: A gets them right.](figure:two_scores)

Look at the leaked questions alone. Now they are the whole, so divide by them:

$$
P(\text{A right} \mid \text{leaked}) = \frac{ {{- two.both -}} }{ {{- two.leaked -}} } = {{ two.on }}
$$

For the clean questions, cross out the leaked ones, above the line and below it:

$$
P(\text{A right} \mid \text{clean}) = \frac{ {{- two.right }} - {{ two.both -}} }{ {{- two.all }} - {{ two.leaked -}} } = \frac{ {{- two.off_right -}} }{ {{- two.not_leaked -}} } = {{ two.off }}
$$

The makers would report one number for A, {{ two.score }}. It mixes two very different ones. On the leaked questions, whose answers it may have seen, A gets {{ a_leaked }}% right, and on the clean ones only {{ a_clean }}%. People call a test with leaked questions **contaminated**. If you want to know how A will do on questions that nobody has asked before, the second number tells you more.

The slip here is to answer {{ two.share }} for the clean questions. That is a share of the whole test: the questions that are clean and that A gets right. But you were asked for a share of the clean questions only.

If this checkpoint was harder than it should be, the practice problem for it is again *One Token at a Time*.

## Next

The second model. This time you see its answers, and not which questions have leaked.
