## One learning rate for two slopes

The slopes are

$$
\frac{\partial L}{\partial w_1} = {{ show.slopes[0] }} \qquad \frac{\partial L}{\partial w_2} = {{ show.slopes[1] }}
$$

With $\eta = {{ show.valley_rate }}$, a step turns

$$
w_1 \ \text{into}\ \ {{ show.turns[0] }} \qquad\quad w_2 \ \text{into}\ \ {{ show.turns[1] }}
$$

So every step brings ${{ show.flat }}$ a little closer to 0. But ${{ show.steep }}$ gets the other sign: the run jumps to the other side of the valley. These are the three steps{{ show.walk_rounded }}:

$$
{{ show.walk }}
$$

![The three steps from S and a fourth one, with your learning rate (left) and with a larger one (right).](figure:two_rates)

Look at the left map. Across the valley the loss is steep, so the run jumps from side to side. Along the valley it is much flatter, so the run moves on slowly there. Together this is a zigzag. It is not the straight way to the lowest point, but it leads down: the loss falls from {{ show.falls }}.

## Why not a larger learning rate?

It would make the steps along the valley longer. But there is only one learning rate for both weights, so the jumps across the valley get longer too. On the right map, with $\eta = {{ show.larger }}$, every jump ends further out than the one before. There the loss climbs, from {{ show.climbs }}.

So the learning rate has to be small enough for the steep direction, and then the run is slow in the flat one. People have measured how the loss of real networks bends. In a few directions it bends strongly, and in most of the others it is almost flat.

Practise next with *Sure and Wrong*, where you find yourself how hard the loss pulls at one weight.
