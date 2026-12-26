## The layer trains the network, then disappears

With your layer the same twenty convolutions train, and yet the network you handed in has no such layer.

![How much a layer's output differs from picture to picture, before the first training step.](figure:spread)

In training, the layer sets the scale of every channel again after every convolution. Better initial weights, such as [He initialisation](concept:weight-initialization), set a good scale too, but only once: then training moves the weights, and nothing holds the scale. With He initialisation the plain network passes in 8 of 9 runs at a learning rate up to 0.003, in 4 of 9 at 0.01 and in none at 0.03. With your layer all nine pass at each of these rates.

## Folding

When the network is used, everything in the layer except $x$ is fixed, so the scale and the shift can be worked out once:

$$a = \frac{\gamma}{\sqrt{\text{running var} + \varepsilon}} \qquad b = \beta - a \cdot \text{running mean}$$

This is called **folding**. One step further, `a` is multiplied into the kernel and `b` becomes its bias, and the layer costs nothing at all. Tools that prepare a network for use do exactly this ("fuse conv and bn").

## The statistics must look like the data

Folding works because the running statistics describe the data. Here is one training of the reference on each of the three tests, folded with different statistics. The numbers are the test pictures it gets right, in percent:

```
                                                test 1    test 2    test 3
the running statistics, as the reference does     99.3     100.0      99.6
one training batch of 64                          99.2      99.9      99.7
8 pictures                                        98.5      90.0      98.1
64 pictures of one class                          88.8      89.7      81.0
a single picture                                  80.8      43.6      59.3
gamma and beta alone, no statistics               10.0      11.2      10.0
```

One mixed batch of 64 is enough. The fewer the pictures, the more the statistics are noise, and those of one class describe that class only.

The same thing happens without any folding when you forget `model.eval()`: the network then normalises every test batch with that batch's own statistics. A large mixed batch hides the mistake. If your accuracy changes with the batch size, or with the order of the test set, look there first.

So when a paper's block reads "conv, BN, ReLU", the middle box is two functions: one that needs a batch and keeps a deep network trainable, and one that is only a scale and a shift.
