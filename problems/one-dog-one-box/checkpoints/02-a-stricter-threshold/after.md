## Whether a box is a find depends on the boxes above it

![Your list with both thresholds. Green: the IoU with which a box claims a dog. Below it, the column is gray.](figure:both_thresholds)

Box {{ near.n }} claimed dog {{ near.dog }} with an IoU of {{ near.iou }}. At 3/4, that is not enough any more.

But now follow the column of dog {{ near.dog }} down. Box {{ near.n }} does not claim the dog, so the dog is still free when it is the turn of box {{ better.n }}. This box fits it with {{ better.iou }}, and claims it. At 1/2 it was a false alarm, and at 3/4 it is a find.{% if also %} The same happens to box {{ also.n }} with dog {{ also.dog }}.{% endif %}

Nothing about box {{ better.n }} itself has changed: not its place, not its score, not its IoU. What has changed is a box above it. **So you cannot judge a box alone. For every threshold, you start again at the top of the list.**

The slip is to keep the marks from 1/2, and only to add the boxes that do not reach 3/4. Then box {{ better.n }} stays marked, and it looks as if the detector had not found dog {{ near.dog }}.

The COCO benchmark really does start again each time. It uses ten thresholds, 0.50, 0.55 and so on up to 0.95, and goes through the list again for each. Then it takes the mean of the ten results. So a detector does well there only if its boxes fit closely.

## Next

Once every box is judged, you can count. At 3/4, {{ finds }} of the {{ count }} boxes are finds, and {% if finds == 3 %}all 3 dogs{% else %}{{ finds }} of the 3 dogs{% endif %} are found. These two shares are the [precision and the recall](concept:precision-and-recall) of the detector. In *Average Precision* you write the code that applies the rule to thousands of boxes, and makes one number out of these shares. In *Non-Maximum Suppression* you remove second boxes on the same dog before anybody judges them, without knowing where the dogs are.
