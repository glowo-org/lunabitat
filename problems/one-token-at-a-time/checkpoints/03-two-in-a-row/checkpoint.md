---
title: Two words in a row
kind: answer
fields: [pair, some]
label_pair: "The probability that both words are adjectives"
label_some: "The probability that at least one of the two words is an adjective"
---
Now the model writes two words after "The robot picked up the". It draws the first word. Then it reads the text again, with the new word in it, and makes the table for the second word. So the second table depends on which word came first.

This time somebody has given the sampler a short list of allowed words. Only `{{ two.x }}` and `{{ two.y }}` may come first, and after each of them only four words. The sampler crosses out all the others:

![Left: the first word. Right: the table for the second word, after each of the two.](figure:two_tables)

These are the chances after the crossing out, so the lines of every table make 100% again. After `{{ two.y }}`, the word `full` is an adjective here, as in "the {{ two.y }} full of sand".

## What to submit

- The probability that both words are adjectives.
- The probability that at least one of the two words is an adjective: the first, or the second, or both.

Each is a number from 0 to 1, not a percent.

<!-- hints -->
A square cut into strips, each strip cut again?

<!-- hint -->
Which part of the square has no adjective at all?
<!-- /hints -->
