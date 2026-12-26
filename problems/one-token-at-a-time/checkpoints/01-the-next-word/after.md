## An event is a set of lines

![Your table again. A blue mark: the word is {{ a_kind }}. An orange mark: it starts with `{{ letter }}`. The green lines have at least one mark.](figure:counted)

Only one word comes next. So out of 100 sentences, each one belongs to one line, and you may add up the lines where the event happens. That is all an event is here: a set of lines. **Its probability is the sum of their chances**, each line once:

$$
{{ one.sum }} = {{ one.either }}
$$

The other lines, {{ one.rest }}, stand for the sentences where the event does not happen. All the lines together make 1, so you do not even have to add them:

$$
1 - {{ one.either }} = {{ one.neither }}
$$

## A line with two marks

The slip is to add the two events, not the lines. In your table the {{ kinds }} have {{ one.A }} together, and the words that start with `{{ letter }}` have {{ one.B }}. That makes {{ one.twice }}, which is too much, because {{ one.overlap }} {% if one.overlaps == 1 %}has{% else %}have{% endif %} two marks and went in twice. Take {% if one.overlaps == 1 %}its{% else %}their{% endif %} {{ one.overlap_sum }} out once. For any two events $A$ and $B$:

$$
P(A \text{ or } B) = P(A) + P(B) - P(A \text{ and } B)
$$

Here $P$ is short for "the probability of", and "or" allows both.

In the lost table you knew three of these four numbers. Add $P(A)$ and $P(B)$, and the words with two marks are counted twice. So $P(A \text{ and } B)$ is how much that sum is above $P(A \text{ or } B)$:

$$
P(A \text{ and } B) = {{ one.lost_A }} + {{ one.lost_B }} - {{ one.lost_either }} = {{ one.lost_both }}
$$

## Next

So far, every line of the table could come. Now some lines are crossed out before the word is drawn.
