## Rare cracks change only one of the two numbers

![Gray: all the cuts of the first bridge, joined by a line. Black: the same cuts on the second bridge. The arrows show where A and C have gone.](figure:both_curves)

Take cut C. The recall looks only at the photos with a crack. They are the same as before, and C finds {{ C.found }} of the {{ cracks }} again. So the recall does not change.

The precision looks at all the alarms. The {{ C.found }} right ones are still there, but the {{ C.false }} false ones have become {{ C.false_there }}:

$$
\frac{ {{- C.found -}} }{ {{- C.found }} + {{ C.false -}} } {{ C.here_is }} \qquad \text{becomes} \qquad \frac{ {{- C.found -}} }{ {{- C.found }} + {{ C.false_there -}} } {{ C.there_is }}
$$

So A and C drop straight down. B stays where it was, because {{ times }} times no false alarm is still no false alarm.

Each of the two lines is called a **precision–recall curve**. Every cut is one point on it, so it shows all the choices this network gives you. Both lines go down and up, as the share of right alarms did on your strip. The network is the same on both bridges, and yet the second curve falls much lower. So a curve does not belong to the network alone. It also depends on how rare the cracks are.

For the repair team (C) this is bad news. They wanted at least two thirds of their alarms to be right. On the second bridge, only {{ C.found }} of the {{ C.alarms_there }} alarms of their cut are right. To get what they want, they need the cut of the traffic office (B) there, and it finds only {{ B.found }} of the {{ cracks }} cracks. A and B can keep their cuts: A still misses no crack, and B still raises no false alarm. **Choose a cut on photos where cracks are as rare as in the place where you will use it.**

## Do not divide the precision by {{ times }}

A common slip is to divide the precision by {{ times }}, because there are {{ times }} times as many false alarms. For C this gives ${{ C.found }}/{{ C.alarms }} \div {{ times }} {{ C.divided_is }}$, which is too low. Only the false alarms are {{ times }} times as many. The right ones are {{ C.found }}, as before, and they are among the alarms too.

## Next

*What a Flag Is Worth* asks the same without the scores: you know only how often a program is wrong, and you find out how far its alarms can be believed. In *Average Precision* you write the code that makes one number out of a whole curve.
