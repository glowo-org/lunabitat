## First each kind, then both together

Take only the texts with a light mask. All their words are hidden with the same chance, so you can count their gaps as before. Then do the same for the heavy masks:

$$
\begin{aligned} \text{light:} \quad & {{ show.of_light }} \\ \text{heavy:} \quad & {{ show.of_heavy }} \end{aligned}
$$

These are two **conditional expectations**: each is an average for texts of which you know the kind. To get the average over all texts, multiply each by the share of its texts, and add. This is an average with weights, and the shares are the weights:

$$
{{ show.w }} \cdot {{ show.g_light }} + {{ show.v }} \cdot {{ show.g_heavy }} = {{ show.answer }}
$$

## The average chance is no shortcut

The slip is to average the two chances first: ${{ show.w }} \cdot {{ show.light }} + {{ show.v }} \cdot {{ show.heavy }} = {{ show.middle }}$. Put into the formula, this gives

$$
{{ show.of_middle }}
$$

That is right for a program that hides every word of every text with chance {{ show.middle }}. But yours never does this.

![Blue: the average number of gaps for every chance. Your answer (green) lies on the straight line between your two kinds of masks. The average chance leads to the orange point on the curve.](figure:curve)

An average with weights lies on the straight line between the two points. The curve bends away from this line, because the formula multiplies the chance by 1 minus the chance. So **put each chance into the formula first, and average last**.

## What to keep

When something is hard to count, look for questions with yes or no that count each thing exactly once, and add up their probabilities. This works because [averages add](concept:expectation), also when the things depend on each other.

## Next

You could always add. But you could multiply only inside one kind of mask, where the words are independent. *When Both Cameras Miss* is about when such a product is allowed. If you have not done it yet, practise it next.
