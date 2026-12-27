## A dog can be found only once

![Your list, from the highest score down. Green: the IoU with which a box claims a dog. Below it, the column is gray: the dog belongs to a box now, and no later box can claim it.](figure:who_claims)

Look at the boxes {{ near.n }} and {{ better.n }}. Both overlap dog {{ near.dog }} most. Box {{ near.n }} comes first, and its IoU of {{ near.iou }} is enough, so it claims this dog, and only this one. Box {{ better.n }} fits the dog much better, with {{ better.iou }}. It is a false alarm all the same, because the dog is claimed already. **A dog can be found only once. A later box cannot find it again, however well it fits.**

Why so strict? Think of a program that counts dogs by counting boxes. For this program, a second box on a dog is one more dog, and that dog does not exist.

And why does the higher score come first, and not the better fit? When the detector is at work, nobody has drawn boxes by hand, so nobody can see which box fits best. The score is all there is. A good detector gives the higher score to the better box, and here it did not.

In papers, a find is called a **true positive**, and a false alarm a **false positive**.

## The dog next to a claimed one

Box {{ between.n }} overlaps dog {{ between.dog }} most, with {{ between.iou }}, and {{ between.dog }} is claimed already. The slip is to stop here and to mark the box. But a box looks at every dog that no earlier box has claimed. Dog {{ between.other }} is free, and the IoU with it is {{ between.other_iou }}. So box {{ between.n }} claims {{ between.other }}, and it is a find.

Not every benchmark does this. COCO looks further, as you did here. The older Pascal VOC stops at the dog with the highest IoU. There, box {{ between.n }} would be a false alarm. So before you compare the numbers of two papers, check that they come from the same rule.

## Next

Box {{ near.n }} became a find with an IoU of only {{ near.iou }}. What if that is not good enough?
