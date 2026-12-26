---
title: Fog and clear air
kind: answer
fields: [both, naive]
label_both: "Of 1,000 pedestrians, the number that both cameras miss, on average"
label_naive: "Of 1,000 pedestrians, the number that the engineer expects both cameras to miss: the engineer knows only what each camera misses in total, and believes that the misses are independent over all pedestrians"
---
Two other cameras, again called A and B, watch another crossing. The log of this crossing also says what the weather was. {{ fog }}% of the pedestrians cross in fog, and the others in clear air:

![What each camera misses, in fog and in clear air.](figure:by_weather)

Read the first row like this: of the pedestrians who cross in fog, A misses {{ a_fog }}%, and B misses {{ b_fog }}%.

Take only the pedestrians who cross in fog: among them, the misses of A and B are independent. Take only those who cross in clear air: among them, the misses are independent too.

## What to submit

Think of 1,000 pedestrians at this crossing.

- How many of them do both cameras miss, on average?
- An engineer knows how many of the 1,000 each camera misses in total, but nothing about the weather. The engineer believes that the misses are independent over all pedestrians. How many does the engineer expect both cameras to miss?

Both are numbers of pedestrians, and they do not have to be whole.

<!-- hints -->
Picture the 1,000 as two separate crowds.

<!-- hint -->
How many crowds does the engineer see?
<!-- /hints -->
