## What changes on the way down

![Your three cuts. The coloured part of each lane covers the photos that raise an alarm.](figure:three_cuts)

Start with a cut above all the scores, and lower it. One photo after the other joins the alarms, and none of them leaves again. So the number of cracks you find never falls, and the number of false alarms never falls either.

You meet cut B first: it finds {{ B.found }} of the {{ cracks }} cracks, without a false alarm. Then comes C, with {{ C.found }} cracks and {{ C.false }} false alarms. The last is A. It finds {% if C.missed == 1 %}the one crack{% else %}the {{ C.missed }} cracks{% endif %} that C still misses, and this costs {{ A.false - C.false }} more false alarms. Is that a good price? The scores cannot tell you, only the people who work with the alarms.

The **share** of the alarms that are right is different: it goes down and up. It falls when a photo without a crack joins, and it rises when one with a crack joins. Look at your strip between B and C. When there are {{ dip.alarms }} alarms, only {{ dip.found }} of them are right, which is less than two thirds. But go on: of {{ C.alarms }} alarms, {{ C.found }} are right, and that is enough again. A common slip is to stop at the first place where the share is too small. So look at the whole strip before you choose C.

## Next

The three cuts are chosen, and the network goes to another bridge. What are the cuts worth there?
