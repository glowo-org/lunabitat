## Multiply along a path

![Each path from left to right is one kind of text, and its probability is the product along it. The green ones have at least one adjective, and the top one has two.](figure:tree)

Let the model write the two words many times. A share of {{ path.a }} of the texts starts with `{{ two.x }}`. Of these texts, a share of {{ path.n }} goes on with an adjective: ${{ path.n_sum }}$, two lines of the table after `{{ two.x }}`. So you need a share of a share, and that is a product:

$$
P(\text{both adjectives}) = {{ path.a }} \cdot {{ path.n }} = {{ path.pair }}
$$

It is the rule of checkpoint 2, with $P(A)$ taken to the other side:

$$
P(A \text{ and } B) = P(A) \cdot P(B \mid A)
$$

The slip is to use the first table twice: ${{ path.a }} \cdot {{ path.a }} = {{ path.same }}$. But the second word is never drawn from that table. It has a table of its own, made after the word before it.

## Add up the paths

The four paths are the lines of a new table, a table of two words. Together they make 1, and it works like the table of checkpoint 1. "At least one adjective" is true on three of its lines. The fourth line is all that is left, so it is quicker to start from there:

$$
P(\text{at least one}) = 1 - {{ path.not_a }} \cdot {{ path.not_m }} = 1 - {{ path.none }} = {{ path.some }}
$$

A longer text only makes the path longer: its probability is the product of the chances of all its words, each from its own table. Reinforcement learning for large models changes this number. It makes the answers that earned a reward more likely, and the others less.

So whatever you want to know, look for the lines where it happens and add them up. When some lines have been crossed out, divide by what is left. Practise this next in *What a Flag Is Worth*, where you see a sign, and ask how likely its cause is.
