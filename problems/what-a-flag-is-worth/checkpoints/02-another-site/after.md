## The filter is the same, the worth is not

![The uploads of both sites, with the generated ones on the left of each. The coloured parts have a flag.](figure:two_sites)

Compare the two pictures. The coloured parts have the same heights, because the filter is the same. Only the widths are different. On the second site the generated pictures take more room, and so they have most of the flags.

The area of each part is a product along a path. Two paths end with a flag, one from a generated picture and one from a real photo:

$$
P(\text{generated} \mid \text{flag}) = \frac{ {{- two.s }} \cdot {{ two.hit -}} }{ {{- two.s }} \cdot {{ two.hit }} + {{ two.not_s }} \cdot {{ two.false -}} } = \frac{ {{- two.right -}} }{ {{- two.flagged -}} } = {{ two.worth }} {{ two.worth_is }}
$$

On the first site it was {{ one.worth_about }}. This way from a sign back to its cause is called **Bayes' rule**. Above the line is the path from the cause you ask about to the sign. Below the line are all the paths to this sign, added up:

$$
P(\text{cause} \mid \text{sign}) = \frac{P(\text{cause}) \cdot P(\text{sign} \mid \text{cause})}{\text{the sum of all paths to the sign}}
$$

This is the rule of conditional probability again: above the line is $P(\text{cause and sign})$, below it is $P(\text{sign})$.

"No flag" is a sign too, and the rule is the same:

$$
P(\text{generated} \mid \text{no flag}) = \frac{ {{- two.s }} \cdot {{ two.miss -}} }{ {{- two.s }} \cdot {{ two.miss }} + {{ two.not_s }} \cdot {{ two.pass -}} } = \frac{ {{- two.missed -}} }{ {{- two.unflagged -}} } = {{ two.quiet }}
$$

So if the site writes "real photo" under 1,000 pictures without a flag, about {{ two.notes }} of these notes are wrong:

$$
1000 \cdot {{ two.quiet }} {{ two.quiet_is }}
$$

## The two rates are not enough

The slip is to compare the two rates of the filter alone: ${{ two.hit }} / ({{ two.hit }} + {{ two.false }}) {{ two.half_is }}$. This is right only where half of the pictures are generated. Test sets for such filters are often made like that, half and half. So when somebody tells you how often the flags of a filter are right, ask how common generated pictures were where they counted.

## Next

Go back to the first site, where generated pictures are rare. How good must a filter be before you can believe its flags there?
