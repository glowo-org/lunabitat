## The score is the logarithm of the odds

To get from $p$ back to $z$, turn both sides of $p = \frac{1}{1 + e^{-z}}$ upside down, and take 1 away:

$$
1 + e^{-z} = \frac{1}{p} \quad\Longrightarrow\quad e^{-z} = \frac{1 - p}{p} \quad\Longrightarrow\quad e^z = \frac{p}{1 - p}
$$

The number $\frac{p}{1 - p}$ is called the **odds**: the chances for a bird, divided by the chances against it. Your first photo has $p = {{ show.p0 }}$, so its odds are ${{ show.a }}$ to ${{ show.rest }}$. The logarithm brings the score down from the exponent:

$$
z = \ln\frac{p}{1 - p} = {{ show.z }} \approx {{ show.z_dec }}
$$

## Add to the score, multiply the odds

![The chances of your first photo, against a bird (gray) and for one (blue), before and after its score has grown by $\ln {{ k0 }}$.](figure:odds)

When the score grows by $\ln {{ k0 }}$, the odds are multiplied by ${{ k0 }}$:

$$
e^{z + \ln {{ k0 }}} = e^z \cdot e^{\ln {{ k0 }}} = {{ k0 }} \cdot e^z
$$

So the {{ show.a }} for a bird {% if show.a == 1 %}becomes{% else %}become{% endif %} {{ show.ka }}, and the {{ show.rest }} against it {% if show.rest == 1 %}stays{% else %}stay{% endif %}. The new probability is

$$
p = {{ show.p2_sum }} = {{ show.p2 }}
$$

Your second photo must get from the odds ${{ show.start_odds }}$ to the odds ${{ show.goal_odds }}$. That is ${{ show.times }}$ times as much, so its score must grow by ${{ show.grow }} \approx {{ show.grow_dec }}$.

The slip is to multiply the probability itself: ${{ k0 }} \cdot {{ show.p0 }} = {{ show.kp }}$. {% if show.above %}No probability is above 1.{% elif show.one %}Then the network would be completely sure after one small step.{% else %}Do this a few more times, and you are above 1, where no probability can be.{% endif %} Odds can grow without end, and a probability cannot.

## Next

The same step of the score does not move every probability by the same amount. How much does it move the probability at one given score?
