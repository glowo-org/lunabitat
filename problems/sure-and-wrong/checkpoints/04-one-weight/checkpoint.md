---
title: One weight
kind: answer
fields: [lw, lw2]
label_lw: "First photo, with the feature $x = {{ show.x }}$: the slope of its log-loss with respect to the weight $w$"
label_lw2: "Second photo, with the feature $x = {{ show.x2 }}$: the slope of its log-loss with respect to the weight $w$"
---
The last layer of the network makes the score as a sum. One **weight** $w$ stands in one term of it:

$$
z = w \cdot x + \text{other terms, without } w
$$

Here $x$ is a **feature**, a number that the layers before have worked out for this photo. The weight is the same for every photo, the feature is not.

![The last layer, for each of your two photos: features on the left, the score on the right. The thick line is the weight $w$, and it starts at the feature $x$.](figure:last_layer)

## Two photos

- The first photo is the one of checkpoint 3. {% if show.bird %}It shows a bird{% else %}There is no bird in it{% endif %}, and its score is $z = {{ show.z3 }}$. Its feature is $x = {{ show.x }}$.
- {% if show.bird %}There is no bird in the second photo{% else %}The second photo shows a bird{% endif %}, and its score is $z = {{ show.z4 }}$. So here the network is right, but not sure. Its feature is $x = {{ show.x2 }}$.

As before, the log-loss is $-\ln p$ for a photo with a bird. For a photo without one it is $-\ln(1 - p)$.

## What to submit

- The slope of the log-loss of the first photo with respect to $w$.
- The slope of the log-loss of the second photo with respect to $w$.

Give both with their signs.

<!-- hints -->
A change in $w$: how much does $z$ change?
<!-- /hints -->
