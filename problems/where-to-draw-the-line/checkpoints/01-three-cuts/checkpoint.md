---
title: Three cuts
kind: answer
fields: [cuts]
label_cuts: "**A**: no missed crack, and then as few false alarms as possible. **B**: no false alarm, and then as many cracks found as possible. **C**: at least two thirds of the alarms are right, and then as many cracks found as possible."
on_cuts: place_cuts
within_cuts: 0.02
---
The drone has taken {{ photos }} photos of an old bridge. An inspector has looked at all of them, so here you know which ones show a crack. Each photo shows one crack or none.

![Your {{ photos }} photos, each at the score that the network gave it. Filled: a crack. Hollow: no crack.](figure:your_photos)

A photo raises an alarm if its score is the cut or higher. The alarm is right if the photo shows a crack, and false if it does not. A crack without an alarm is missed.

Three groups of people want to use the network, and each group needs its own cut:

- **A, the engineers**, fear that the bridge will break. They want no missed crack. Of all the cuts that give them this, they take the one with the fewest false alarms.
- **B, the traffic office**, closes the bridge for a day after every alarm. They want no false alarm. Of all the cuts that give them this, they take the one that finds the most cracks.
- **C, the repair team**, climbs to the place of every alarm. They want at least two thirds of their alarms to be right: of 12 alarms, 8 or more. Of all the cuts that give them this, they take the one that finds the most cracks.

## What to submit

On the next page, drag the cuts A, B and C to their places. Each has a lane of its own there, below the photos, and a line that goes up through them, so that you see which photos the cut is between.

For each cut, only one pair of neighbouring photos is correct. Anywhere between these two passes.

<!-- hints -->
For cut C: start at the left end?
<!-- /hints -->
