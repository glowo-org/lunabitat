## Take the large part out

For a photo with a bird, $-\ln p = \ln\frac{1}{p} = \ln(1 + e^{-z})$. For a photo without one, $1 - p = \frac{1}{1 + e^z}$, so the loss is $\ln(1 + e^z)$. Both are the same formula:

$$
\text{log-loss} = \ln(1 + e^m), \qquad m = \begin{cases} -z & \text{with a bird} \\ z & \text{without} \end{cases}
$$

Read $m$ as how far the score is on the wrong side. Below 0, the score is on the right side.

A large $m$ is the trouble, because $e^m$ has no room. So take $e^m$ out of the sum as a factor, and let the logarithm turn the product into a sum:

$$
\ln(1 + e^m) = \ln\big(e^m \cdot (e^{-m} + 1)\big) = m + \ln(1 + e^{-m})
$$

Now the exponent is below 0, and nothing can overflow. Use this for $m$ above 0, and the first formula for $m$ below 0:

$$
\begin{array}{c|r|l|r} \text{photo} & m & & \text{log-loss} \\ \hline {% for q in show.photos %}\text{ {{- q.name -}} } & {{ q.m }} & {{ q.rule }} & {{ q.value }}{% if not loop.last %} \\ {% endif %}{% endfor %} \end{array}
$$

The losses are rounded. For the two large scores, what is missing is far too small to matter.

![The log-loss over $m$ (purple). It follows the dashed line, which is 0 up to $m = 0$ and $m$ after that. Green: your two ordinary photos, and what the logarithm adds to the line there.](figure:line_and_gap)

So photo {{ show.lost.name }} costs {{ show.lost.value }}, not `inf`. A score that is far out on the wrong side costs about its distance from 0.

The `inf` does real harm in training. From it the program gets a slope that is `inf` or `nan` (not a number), and one training step writes it into the weights.

## Do not cut the probability off

A common repair is to keep $p$ away from 0 and 1, for example between $10^{-7}$ and $1 - 10^{-7}$. The `inf` is gone. But then every photo whose score is more than about 16 on the wrong side costs the same, $-\ln(10^{-7}) \approx 16.1$. When its score moves a little, this number does not change: the slope is 0, and the photo pulls no more.

That is why libraries have a loss that takes the score, not the probability, such as `binary_cross_entropy_with_logits` in PyTorch (a **logit** is another name for the score). For more than two classes, [softmax and cross-entropy](concept:softmax-and-cross-entropy) do the same with one score for each class.

## Next

The logarithm helped twice. It cancelled the flat part of the sigmoid, and it brought a number that is too large for the computer back to an ordinary size. Practise $e^x$ and $\ln$ next in *When to Stop*, where you look for the best moment to end a training run.
