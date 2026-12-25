## Far enough, and no further

With the best last layer we could give it, the frozen backbone did not get past 85%. Yours gets at least 87%, and the reference 92% to 94%, from the same 160 pictures. The backbone had to move. How far it moves is set by its learning rate.

Below, the backbone learns at different rates, and the last layer at 0.01 (for the last two points, at the same rate as the backbone). Afterwards the fine-tuned backbone is frozen again and probed on the **chalk** runes of checkpoint 1: what is left of what it knew.

![Accuracy after fine-tuning at different rates. Each bar runs from the lowest result on the three tests to the highest.](figure:rates)

- **Too small, and the backbone does not arrive.** At 0.0001 it has hardly moved after 1000 steps.
- **Too large, and it forgets where it started.** At 0.1 the chalk runes are half gone, and the hollow ones are no better than what the same recipe gets *from scratch* at that rate (76% to 86%). The first epochs have overwritten the weights, and the 560 000 pictures no longer count for anything.
- **In between, it is a trade.** Each step up to 0.01 buys accuracy on the new pen and pays with some of the old chalk.

So let the backbone move a little: enough for your pictures to correct it, not so much that they have to replace it.

## The statistics belong to the weights

The reference keeps its `BatchNorm2d` layers in `train()` mode and hands in the statistics they end with. With the layers in `eval()` mode, the same recipe gets 86% to 91%: means and variances recorded on chalk do not describe what a hollow stroke sends through the network.

One slip undoes everything. Fine-tune in `train()` mode, then hand in the trained weights with the *chalk* statistics, and the judge's network gets 5%, a guess: every weight was trained for activations normalised one way, and the judge normalises them another. A network that is good in `train()` mode and useless in `eval()` mode has this trouble.

## What the start is worth

It depends on how many labels you have. Here are the same runes, in the hollow pen, with fewer pictures and with more:

```
pictures     frozen backbone,     fine-tuned     from scratch,     from scratch,
per rune     new last layer                      tuned             first try
 2           65% to 70%           66% to 72%     36% to 48%        14% to 22%
 5           78% to 80%           85% to 88%     77% to 84%        49% to 52%
 8           81% to 84%           92% to 94%     88% to 92%        67% to 73%
20           86% to 87%           97%            96%               88% to 91%
50           88% to 90%           98%            98%               96%
```

"First try" is the recipe of the experiment in checkpoint 1, and "tuned" the best one we found.

The fewer the labels, the more the backbone is worth. At two pictures of each rune, freezing it is nearly as good as fine-tuning. At 50, training from scratch has caught up, and the frozen backbone comes last: its features cannot change, and a linear layer soon has all it can use.

Detectors show the same on photographs. He et al., "Rethinking ImageNet Pre-training" (2019), trained them from random weights and matched the pretrained ones, given a longer schedule. Only when the labelled set was cut to about a thousand pictures did pretraining win clearly.

When a paper builds on a backbone, three questions tell you how to read it: what the backbone was trained on, how far the new pictures are from those, and how much of it was allowed to move.
