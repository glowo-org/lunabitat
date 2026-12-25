## What the layer erases, the gradient leaves out

However you wrote your backward pass, it simplifies to one line per channel. Write $g = \gamma \cdot dy$ for the gradient that arrives at $\hat{x}$, and a bar for the mean over the $m$ numbers of the channel:

$$dx = \frac{1}{\sqrt{\sigma^2 + \varepsilon}} \left( g \;-\; \overline{g} \;-\; \hat{x} \cdot \overline{g \, \hat{x}} \right)$$

![The Example, one bar for each input $x$ (gray, below), all divided by $\sigma = 2$. The 8 that arrives at the last input becomes a 3, and other inputs get a share.](figure:taken_out)

Two things are taken out of the gradient before it is passed on:

- **Its mean.** Add the same number to every input of the channel, and the layer subtracts it again. The loss cannot depend on it, so `dx` sums to 0 over the channel.
- **Its part along $\hat{x}$.** Stretch the channel about its mean, and the layer divides the stretch out again (exactly so when $\varepsilon = 0$).

Code that treats the mean and the variance as constants keeps both, and answers 8 for the last input.

So a convolution in front of this layer needs no bias. The layer erases it on the way forward, and the bias's gradient, the sum of `dx` over its channel, is 0. That is why networks write `nn.Conv2d(..., bias=False)` in front of a normalisation.

<!-- page -->

## The layer when the network is used

What you wrote is only for training. When the network is used, the class of a picture must not depend on what else is in the batch, and there may be no batch at all. So the layer has a second mode, and it is a different function.

**While training** it does what you wrote, and it also keeps a running average of the statistics it sees. In PyTorch, after every batch:

```python
running_mean = (1 - momentum) * running_mean + momentum * batch_mean
running_var  = (1 - momentum) * running_var  + momentum * batch_var     # here PyTorch divides by m - 1
```

with `momentum = 0.1`, starting from a mean of 0 and a variance of 1. These two are not parameters: no gradient reaches them.

**When the network is used** (`model.eval()`), the layer computes no statistics. It takes the running ones:

$$y = \gamma \cdot \frac{x - \text{running mean}}{\sqrt{\text{running var} + \varepsilon}} + \beta$$

Everything on the right except $x$ is now fixed: four numbers per channel, a scale, a shift, a running mean and a running variance. The output for a picture depends on that picture alone, and the layer is one multiplication and one addition per channel.

You can train with one function and use the other only because, by the end of training, the running statistics agree with those of the batches.

## Next

So far this is one layer on its own, and nothing here shows why a network needs it. Next you train a deep network, first without the layer and then with it. In PyTorch it is `nn.BatchNorm2d`, with both of its modes.
