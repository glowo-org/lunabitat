## Every pull counts, also a loss

Suppose that machine A is the better one. How likely is your run then, with wins and losses in exactly this order? The pulls do not influence each other, so you multiply along the path. Do the same for the case that it is the worse one:

$$
\begin{aligned} \text{better:} \quad & {{ two.path_a }} = {{ two.x }} \\ \text{worse:} \quad & {{ two.path_b }} = {{ two.y }} \end{aligned}
$$

Before the first pull, both were equally likely. So both paths start with 0.5 again, and it cancels:

$$
P(\text{A is better} \mid \text{your run}) = \frac{ {{- two.x -}} }{ {{- two.x }} + {{ two.y -}} } = {{ two.good }} {{ two.good_value }}
$$

![How likely each possibility is, at the start and after every pull. Orange: machine A is the better one, with its probability above. Below: the pull, and how likely it was with the better and with the worse machine.](figure:pull_by_pull)

You can also go pull by pull. Multiply the two shares by the two numbers under the coin, and scale them up to 1 again. The next pull starts from there, and you end at the same number. A win makes it more likely that machine A is the better one, and a loss makes it less likely.

The slip is to count only the wins: ${{ two.wins_a }} / ({{ two.wins_a }} + {{ two.wins_b }}) {{ two.only_wins_value }}$. But a loss is a sign too. The better machine pays nothing with probability {{ two.not_a }}, the worse one with probability {{ two.not_b }}.

## Next

You have one coin left. Which machine should get it?
