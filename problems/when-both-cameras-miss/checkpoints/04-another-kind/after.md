## The same fog for all three

![Of 1,000 pedestrians, those that every device at the crossing misses: in fog (dark) and in clear air (light).](figure:what_is_left)

With three cameras, there are three factors in each weather:

$$
\begin{aligned} \text{in fog:} \quad & {{ two.in_fog }} \cdot {{ two.qa }}^3 = {{ four.fog_three }} \\ \text{in clear air:} \quad & {{ two.in_clear }} \cdot {{ two.ra }}^3 = {{ four.clear_three }} \end{aligned}
$$

Together, that is {{ four.three }}, so {{ four.three_people }} of 1,000 pedestrians. In clear air, hardly anybody is missed now. Nearly all the people who are still missed cross in fog, where all three cameras are bad at the same time.

The heat sensor misses {{ heat }}% in fog and {{ heat }}% in clear air. The weather makes no difference for it, so a miss of A, which tells you something about the weather, tells you nothing about the sensor. The two are independent over all pedestrians, and you may use the short product:

$$
1000 \cdot {{ two.a }} \cdot {{ four.s }} = {{ four.thermal }}
$$

Alone, the sensor is worse than the camera: it would miss {{ four.sensor }} of 1,000 pedestrians, and A misses {{ three.a_people }}. But it is good where the camera is bad: in fog it misses {{ heat }}%, and every camera like A misses {{ a_fog }}%. So beside A, it helps more than two more cameras.

## Ask why it fails

The slip is to use the short product for the three cameras too: $1000 \cdot {{ two.a }}^3 {{ four.cubed_is }}$. The opening counted a third camera in the same way. That is right only if nothing makes the cameras fail together.

So before you put a second device beside the first, do not only ask how often it fails. Ask why it fails. Real heat sensors also see less far in thick fog, so ask it about them too.

The same is true for networks that vote on a photo. If they have learned from the same photos, they are often wrong about the same new photos, and then the vote cannot correct them.

You may multiply two chances when one event tells you nothing about the other. If they have a common cause, follow one path for each state of the cause: how common this state is, times the two chances in it. Then add the paths.

## Next

Here you followed every path by hand. In *Keep the Worlds That Fit*, the problem to practise next, you write one function that answers all questions of this kind.
