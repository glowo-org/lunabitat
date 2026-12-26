## What the 128 numbers know

Your layer is 2580 numbers, fitted to 100 pictures, and it gets at least 93% of the test pictures right, all of them runes its backbone has never seen. The network you trained from scratch had forty times as many numbers to fit. It got 60% to 70% with a first recipe, and about 90% with the best one we found.

Go back one page and look at the two rows under your mistakes: the training pictures closest to a test picture.

- **By pixels**, the closest pictures have a similar background and their ink in roughly the same place. Which rune it is plays no part. Taking the class of the closest one gets 9% of the sample's test pictures right, where a guess gets 5%.
- **By the backbone's features**, the closest pictures are drawings of the same rune: larger, thinner, turned, elsewhere on the canvas. The same rule now gets 92%.

![Three of the sample's runes, five training pictures of each. Each dot is a picture, its numbers squeezed onto two axes: pictures that are alike lie close together.](figure:close_together)

So the backbone has already done the hard part, and for runes that were not among its 200. To tell those apart it had to learn what all runes are made of, and what never matters: where the rune lies, how thick the chalk is, which strokes are strays. Your twenty runes are made of the same things.

That is why a linear layer is enough, and why five pictures of a rune are enough for it. What you borrowed is the training, not the architecture: give the same network the weights PyTorch draws, and a linear layer on its 128 features gets 10% to 14%.

Methods that learn from pictures without labels, such as DINO (2021), are compared by exactly what you just did: freeze the network, fit a linear layer to its features, and report that layer's accuracy.

## Next

A probe trusts the backbone completely: whatever its features do not show, no linear layer can bring back. Here that was safe, because the new runes were drawn in the same chalk as the old ones. The next twenty are not.
