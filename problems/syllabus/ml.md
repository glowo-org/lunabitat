# Machine learning (`ml`)

DRAFT for the owner's review (W-026, job 4).

What CV needs of machine learning (D-016): what learning from examples can and cannot do, how a network is trained and why training fails, and how to measure the result honestly. What is special to images (convolutions, detection, segmentation, fine-tuning a backbone) stays in `cv.md`. Left out on purpose: decision trees and boosting, recommender systems, reinforcement learning. `linear-classifier`, `backprop`, `training-loop`, `generalization`, `normalization-layers`, `kmeans` and `confusion-matrix` came from the CV topics with their ids, so the CV problems that train them count here too.

Reading for the whole subject: Prince, *Understanding Deep Learning* (UDL, free, https://udlbook.github.io/udlbook/); Stanford CS231n, notes (https://cs231n.github.io/); Murphy, *Probabilistic Machine Learning: An Introduction* (free, https://probml.github.io/pml-book/book1.html).

## examples — Learning from examples

goal: tell a model that has understood from one that has learnt its examples by heart, and choose its settings without cheating.
read: CS231n, "Image Classification"; UDL, chapters 8 and 9.

- nearest-neighbours: answering with the closest examples; the number of neighbours, and what "close" means · after: dot-product
- feature-scaling: why one large feature drowns the others, and how to put them on one scale · after: nearest-neighbours, variance-rules
- generalization: validation splits, overfitting, regularisation and augmentation · after: nearest-neighbours
- cross-validation: choosing settings when there are few examples, with the test set left alone · after: generalization
- bias-variance: the two ways a model can be wrong, and which one more data mends · after: generalization, estimator

## classifiers — Linear classifiers and their losses

goal: train a classifier by hand and in code, and say what its loss punishes.
read: CS231n, "Linear Classification" and "Optimization"; UDL, chapter 5.

- softmax-loss: scores into probabilities, the cross-entropy, and its gradient "guess minus truth" · after: cross-entropy, matrix-calculus
- linear-classifier: logistic and softmax regression trained by gradient descent · after: softmax-loss, gradient-descent
- hinge-loss: asking for a margin instead of a probability (the support vector machine) · after: linear-classifier
- class-imbalance: weights and the focal loss, when nearly everything is background · after: softmax-loss

## scores — Measuring a classifier

goal: choose the number that says what matters for the task, and a threshold that fits it.
read: Murphy, section 5.1.

- confusion-matrix: counting true versus predicted classes
- precision-recall: what a lower threshold wins and what it costs · after: confusion-matrix, conditional-probability
- roc-curve: the rates of hits and false alarms, and the area under them as the chance of a right order · after: precision-recall
- calibration: whether "80% sure" is right 80 times in 100 · after: confusion-matrix, conditional-probability

## networks — Neural networks

goal: build a small network, send gradients through it by hand, and say why deep ones need care to train.
read: UDL, chapters 3, 4, 7 and 11; CS231n, "Neural Networks" 1 and 2.

- mlp: layers and activations; what a hidden layer can separate that a line cannot · after: linear-classifier, matrix-product
- backprop: gradients of a small network by hand · after: mlp, reverse-mode
- weight-initialization: why the first weights decide whether signals die or explode · after: backprop, variance-rules
- normalization-layers: batch and layer normalisation · after: backprop
- residual-connection: a way round every block, and why very deep networks train with it · after: backprop

## training — Training a network

goal: train a network that learns, and find out why when it does not.
read: UDL, chapters 6 and 9; CS231n, "Neural Networks" 3.

- training-loop: minibatches, learning rate, schedules and seeds · after: backprop, gradient-descent
- optimizers: momentum, Adam and weight decay · after: training-loop
- training-diagnosis: reading loss curves, checking gradients, overfitting one batch first · after: training-loop, finite-differences

## unsupervised — Structure without labels

goal: find groups in unlabelled data, and place images so that similar ones lie close together.
read: Murphy, chapter 21; UDL, chapter 14.

- kmeans: clustering pixels by colour or position
- gaussian-mixture: soft groups with a shape of their own, fitted by EM · after: kmeans, multivariate-gaussian, maximum-likelihood
- embeddings: learning a space where distance means likeness, by pairs and contrasts · after: softmax-loss, nearest-neighbours

## attention — Attention

goal: compute one attention layer by hand, and say what a transformer adds to it.
read: UDL, chapter 12; 3Blue1Brown, "Attention in transformers".

- attention: a weighted mean whose weights the data chooses: queries, keys and values · after: softmax-loss, matrix-product
- positional-encoding: telling a layer that sees a set where each piece stood · after: attention, sinusoid
- transformer-block: attention, a small network, two ways round and two normalisations · after: attention, mlp, normalization-layers, residual-connection
