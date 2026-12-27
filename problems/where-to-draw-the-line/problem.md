---
title: Where to Draw the Line
subject: ml
rating: 900
tags: [classification, metrics]
similar: [confusion-matrix, what-a-flag-is-worth, average-precision]
skills: [precision-recall-curves, confusion-matrix]
gist: "Three cuts on a strip of scored photos, each for a different wish, and where the same cuts stand on a bridge with rarer cracks, both answered on a figure."
composer: Opus 5.6
reviewer: Opus 5.6
---
A drone flies along a bridge and takes thousands of photos of the concrete. A few of them may show a crack, but nobody wants to look at them all. So a neural network looks first, and gives each photo a **score** from 0 to 1. The higher the score, the more the photo looks like a crack to the network.

A score does not say yet what to do with a photo. For that, somebody chooses a number, the **cut** (most people say *threshold*). A photo whose score is the cut or higher raises an **alarm**, and a person looks at it. Nobody looks at the other photos.

![Eight photos, each at its score. Filled: the photo shows a crack. Hollow: it does not. This cut makes two mistakes: it misses one crack, and one of its alarms is false.](figure:one_cut)

Now move the cut in your mind, lower or higher. Wherever it stands, it misses a crack, or it raises a false alarm, or both.

Programs that find objects in photos have such a cut too: YOLO, in the version of the company Ultralytics, shows only what has a score of 0.25 or higher, unless you choose another number.

Which mistake is worse? The network cannot know. It depends on the people who work with the alarms, so they have to choose the cut. And then the network goes to the next bridge, with the same cut. Perhaps that bridge is almost new, and cracks are much rarer there.

The goal of this problem is to choose where a network starts to raise an alarm, and to know what this choice costs, on the bridge you chose it for and on one where cracks are rarer.

There is no code to write. You count, you work with small fractions, and you drag things to their places on a figure, with the mouse, a finger or the arrow keys. Every attempt gets other photos.
