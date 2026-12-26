## The turns and the two ends

Where can the lowest loss of a run be? Take any moment inside the run where the slope is not 0. There the loss is falling or climbing, so a moment just after it or just before it has a lower loss. Only the moments with slope 0 are left, and the two ends of the run, which have a neighbour on one side only.

So you do not need the loss at each of the {{ T2 }} epochs. A few moments are left for each plan. Work out the loss at each of them, and compare:

$$
\begin{array}{r|cccc} & \text{start} & \text{valley} & \text{hump} & \text{end} \\ \hline \text{shorter run} & {{ show.L0 }} & \mathbf{ {{- show.Lv -}} } & {% if mode == "climbing" %}\text{–}{% else %}{{ show.Lh }}{% endif %} & {{ show.L1 }} \\ \text{longer run} & {{ show.L0 }} & {{ show.Lv }} & {{ show.Lh }} & \mathbf{ {{- show.L2 -}} } \end{array}
$$

You can even leave the hump out: it cannot win, because the loss close by is lower.

![The whole curve. Green: the lowest moment of each plan. The dashed line is at the height of the valley.](figure:lowest_of_each)

{% if mode == "climbing" -%}
The shorter run ends before the hump, while the loss is still climbing. So the valley is its best moment.
{%- else -%}
The shorter run ends when the loss is falling again, but it is still above the valley. So the valley is its best moment.
{%- endif %} The longer run gets below the valley after epoch {{ show.back }}, and its last moment is its best one. The lowest loss of the whole run is called the **global minimum**.

## A slope sees only what is close

The slip is to stop at the valley: the slope is 0 there, and the loss is higher on both sides. But a slope tells you only about the moments close by. It does not tell you that the loss will be lower at epoch {{ T2 }}.

A program that watches a run has the same trouble. Often it stops the run when the validation loss has reached no new lowest value for some epochs. This number of epochs is called its **patience**. With a patience of fewer than {{ show.patience }} epochs, it would stop your longer run too early.

## Next

So far, the curve was simply there. Why does a validation loss have a valley at all?
