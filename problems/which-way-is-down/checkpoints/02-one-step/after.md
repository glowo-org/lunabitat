## Close lines, long step

From one line to the next, the loss always changes by {{ gap }}. Where the two lines are close to each other, this happens over a short distance, and the loss is steep. So measure the gap between the two lines around your point, straight across. Then divide:

$$
\begin{array}{c|ccc} & \text{gap} & \text{slope} = {{ gap }} \div \text{gap} & \text{step} = {{ show.rate }} \cdot \text{slope} \\[0.2em] \hline \rule{0pt}{1.1em} {{ show.table }} \end{array}
$$

![Gray: the gap between the two lines around each point. Blue: the steps.](figure:three_steps)

This slope is the length of the gradient. So each step goes straight across the lines, as in checkpoint 1, and its length is in the last column.

Compare {{ show.steepest }} and {{ show.flattest }}. {{ show.flattest }} is further away from the lowest point, and still its step is shorter. A step does not know how far it is to the lowest point. It knows only how steep the loss is where it starts.

## The learning rate is not the length

The slip is to make all three steps equally long, because the learning rate is the same for all. But the learning rate is only one of two factors. The other one is the slope, and it is different at every point.

## Next

After one step, the run stands at another point, and the gradient is different there. What do three steps look like?
