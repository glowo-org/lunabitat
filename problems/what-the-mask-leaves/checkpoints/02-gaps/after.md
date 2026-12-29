## Ask for the beginning

A gap can be one word long, or as long as the text. So what do you ask a word? "Are you hidden?" is not enough: a gap of five words would say yes five times. Look for a question that gets **exactly one yes from each gap**.

Every gap has exactly one first word. So ask: does a gap begin here?

![The first four texts from before. Green: the first word of each gap.](figure:first_words)

The first word of the text begins a gap whenever it is hidden, so with probability {{ show.c }}. Every other word begins a gap if it is hidden and the word before it can be seen. The two are independent, so the probability is

$$
{{ show.c }} \cdot {{ show.q }} = {{ show.start }}
$$

There are {{ show.n1 }} such words, and their averages add:

$$
{{ show.c }} + {{ show.n1 }} \cdot {{ show.start }} = {{ show.gaps }}
$$

Your program hides {{ show.hidden }} words of a text on average, in {{ show.gaps }} gaps. So on average, a gap is {{ show.gap_long }} words long.

Again the answers depend on each other: if a gap begins at word 4, no gap can begin at word 5. And again you may add.

## Let a program count

This program counts in another way. It writes `_` for each hidden word and a space for each seen one, and counts the pieces between the spaces:

```python
import random

def gaps():
    text = "".join("_" if random.random() < {{ show.c }} else " " for _ in range({{ words }}))
    return len(text.split())

print(sum(gaps() for _ in range(100_000)) / 100_000)
```

It prints a number within 0.02 of your answer.

## No word before the first one

The slip is to ask all {{ words }} words the same question: ${{ words }} \cdot {{ show.start }} = {{ show.all_start }}$. But no word stands before the first one, so nothing there has to be seen. It is enough that the first word is hidden.

## Next

So far, the words of every text were hidden with the same chance. A model that learns to write needs more than that.
