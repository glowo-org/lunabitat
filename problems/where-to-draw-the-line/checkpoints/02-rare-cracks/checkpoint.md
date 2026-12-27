---
title: A bridge with rare cracks
kind: answer
fields: [points]
label_points: "First bridge: A finds {{ A.found }} of {{ cracks }} cracks with {{ A.false }} false alarms, B {{ B.found }} with {{ B.false }}, C {{ C.found }} with {{ C.false }}. The second bridge has the same cracks and {{ times }} times as many photos without one. Drag A′, B′ and C′ to their points there."
on_points: place_points
within_points: 0.025
---
These are your three cuts on the first bridge:

![The three cuts, how many of the {{ cracks }} cracks each one finds, and how many false alarms it raises.](figure:three_cuts)

Two numbers say how good a cut is, its [recall and its precision](concept:precision-and-recall):

- the **recall** is the share of the cracks that the cut finds;
- the **precision** is the share of its alarms that are right.

Together they make a point. The recall is read along the bottom, the precision up the side. For example, cut B finds {{ B.found }} of the {{ cracks }} cracks, and all its alarms are right. So its point is $({{ B.found }}/{{ cracks }},\ 1)$.

![The three cuts on the first bridge, as points.](figure:first_points)

## The second bridge

Now the same network goes to a second bridge, and the three cuts stay at the same scores. This bridge is newer, and cracks are rarer:

- It has the same number of photos with a crack as the first bridge, {{ cracks }}, and they have the same scores.
- It has {{ times }} times as many photos without a crack. For each such photo of the first bridge, there are {{ times }} here, all with the same score as that one.

## What to submit

The points of the three cuts on the second bridge: A′ for the cut A, B′ for B, and C′ for C. On the next page, they wait beside the figure. Drag each of them to its place.

The numbers below the figure say where a point is, recall first. A point passes if it is at most 0.025 away from its place. That is about the size of the dot.

<!-- hints -->
Picture one cut's alarms on the second bridge.

<!-- hint -->
Count the right and the false ones separately?
<!-- /hints -->
