# Deep learning (`deep-learning`)

kind: foundation
serves: all three destinations and `language-models`: the parts that networks are built of, the skill of getting them to train, and the craft of an experiment that others can believe.
aim: build and train any of today's networks from its parts on one GPU, find out why a run fails, adapt a large pretrained model, and carry out a small study that holds.

This map owns every part that is the same whatever the data is: the layer, the optimizer, the block, the ways to fit and reuse a large model. What knows that it looks at an image is in `cv`, what knows that it reads text is in `language-models`. Four core stages, cut where the others call: a first network, which is enough for deep `rl` and for the first generators; depth and convolution; attention; and the experiment.

**Research craft has its home here**, in stage 4: runs that can be repeated, a fair baseline, an ablation, seeds, reading a paper, rebuilding a result, writing the claim. It comes as soon as the learner can train something worth a claim, and before every branch. Its statistics are in `probability`, stage 4.

Left out on purpose: recurrent cells and graph networks (in Bits & Bobs), architecture search, training on many machines, compilers.

## 1 — Multilayer networks and their training
kind: core
needs: ml/1
goal: build a multilayer network and its backward pass from nothing, train it with a modern optimizer, and tell from its curves whether the run is healthy.
read: Prince, Understanding Deep Learning, chapters 3 to 7 and 9; Torralba, Isola and Freeman, Foundations of Computer Vision (free online), chapters 12 and 14; Karpathy 2022, The spelled-out intro to neural networks and backpropagation: building micrograd (video); Kingma 2014, Adam; Loshchilov 2017, Decoupled Weight Decay Regularization.

### multilayer-perceptrons — Multilayer perceptrons and backpropagation
goal: compute a network forward and its gradients backward, by hand and with an engine of one's own.
train: by hand on networks with two or three units, typed as numbers; a small automatic differentiation engine in code, tested by hidden checks.
- mlp-forward-pass: push a batch through layers of matrix product and nonlinearity, with shapes and number of weights known beforehand · after: softmax-regression, matrix-multiplication
- hidden-representations: show what a network without a nonlinearity cannot do, and choose weights that bend the plane until a line can finish the job · after: mlp-forward-pass, feature-maps
- backpropagation: pass gradients backward through a small graph of steps, using each result once · after: mlp-forward-pass, multivariable-chain-rule
- layer-gradients: derive the backward pass of a linear layer, of a ReLU and of softmax with cross-entropy, on whole batches · after: backpropagation, matrix-transpose
- reverse-mode-autodiff: write a small engine that records a computation and returns all its gradients · after: backpropagation, finite-difference-check

### first-training-runs — First training runs
goal: train a small network to a target, and know that the code is right.
train: one small data set, a budget of minutes, a target accuracy; broken training scripts to repair; curves to name.
- training-loop: write the loop of batch, forward, loss, backward and step, with separate modes for training and for testing · after: layer-gradients, reverse-mode-autodiff, stochastic-gradient-descent
- weight-initialization: choose the size of the first weights so that signals neither die nor blow up · after: mlp-forward-pass, variance
- overfitting-one-batch: prove a model and its loop correct by driving the loss on a few examples to zero · after: training-loop
- loss-curve-diagnosis: tell from the curves a step that is too large, overfitting, a plateau or a bug · after: training-loop, overfitting

### optimizers-and-regularization — Optimizers and regularization
goal: choose the rule that turns gradients into steps, and hold a network back when it memorizes.
train: optimizers written from their formulas and checked on known functions; small networks trained under a budget, judged by the loss reached.
- momentum: keep a running average of the gradient, say how long it remembers, and see it carry speed through a narrow valley · after: training-loop
- adam: give each weight a step of its own by a running size of its gradient, keep weight decay apart, and say when this helps · after: momentum
- learning-rate-schedules: find a good step by a short sweep, warm up, decay, and clip gradients that spike · after: adam, loss-curve-diagnosis
- regularization-of-networks: hold back a network by weight decay, dropout and stopping early, and tell from its curves which one it needs · after: loss-curve-diagnosis, l1-and-l2-regularization
- weight-averaging: keep a running average of the weights, and evaluate with this steadier copy · after: momentum

## 2 — Deep and convolutional networks
kind: core
needs: deep-learning/1, signals/1, calculus/2
goal: make a network of many layers train, build networks from learned filters that shrink and grow pictures, find the fault in a broken run, and start from someone else's weights.
read: Prince, Understanding Deep Learning, chapters 10 and 11; Ioffe 2015, Batch Normalization; He 2015, Deep Residual Learning for Image Recognition; Odena 2016, Deconvolution and Checkerboard Artifacts (Distill); Karpathy 2019, A Recipe for Training Neural Networks (blog).

### training-deep-networks — Training deep networks
goal: keep signal and gradient alive through many layers.
train: the product of a few Jacobians by hand; activations and gradients measured layer by layer; deep networks that fail to train, to be repaired; logs of broken runs to diagnose in writing.
- vanishing-gradients: follow the size of activations and gradients through many layers as a product of Jacobians · after: chain-rule-with-jacobians, weight-initialization, condition-number
- batch-normalization: normalize over the batch, forward and backward, and know why training and testing differ · after: vanishing-gradients, layer-gradients
- layer-normalization: normalize within one example, for small batches and for sequences · after: batch-normalization
- residual-connections: add a path around a block, and show by its gradients why deep networks need it · after: vanishing-gradients
- failed-run-diagnosis: read losses, gradient sizes and activations of a broken run, name the likely cause, and the test that would confirm it · after: vanishing-gradients, learning-rate-schedules, overfitting-one-batch

### convolutional-networks — Convolutional networks
goal: build networks from learned filters, shrink and grow their feature maps as the task asks, and adapt a pretrained one.
train: shapes, weights and views by hand; layers written from scratch and tested number by number; on the GPU, a small network that returns a picture, and a pretrained one adapted to few examples.
- convolution-layer: compute a layer of learned kernels with channels, strides and padding, forward and backward, and see that a shift of the input shifts the output · after: boundary-handling, impulse-response, layer-gradients
- pooling-and-strides: shrink feature maps by pooling or by strides, and know what is lost · after: convolution-layer, anti-aliased-downsampling
- receptive-field: say which part of the input one output sees, and design a network that sees enough · after: pooling-and-strides
- u-net: shrink, grow again without checkerboard patterns, and pass detail across by skip connections · after: pooling-and-strides, interpolation, residual-connections
- transfer-learning: start from pretrained weights, and choose between frozen features, a new head and full tuning by the amount of data · after: convolution-layer, learning-rate-schedules, regularization-of-networks

## 3 — Attention and transformers
kind: core
needs: deep-learning/2
goal: build a transformer from its parts, train a small one, count its cost, and feed it a second input.
read: Vaswani 2017, Attention Is All You Need; Phuong 2022, Formal Algorithms for Transformers; Prince, Understanding Deep Learning, chapter 12; Su 2021, RoFormer: Enhanced Transformer with Rotary Position Embedding.

### attention — Attention
goal: let every position of a sequence gather what it needs from the others.
train: attention over three or four tokens by hand; a layer in code, checked against known numbers; shapes to trace.
- token-embeddings: turn discrete ids into learned vectors, and vectors back into a score for every id · after: mlp-forward-pass
- dot-product-attention: compute attention as a soft lookup, with masks for padding and for the future · after: token-embeddings
- multi-head-attention: run several lookups side by side, write them as one index formula over batch, head and position, and count time and memory as the sequence grows · after: dot-product-attention
- position-encodings: show that attention ignores order, and give it positions by waves, by learned vectors or by turning pairs of numbers (rotary positions) · after: dot-product-attention, sinusoids, plane-transformations

### transformers — Transformers
goal: stack attention into a network that trains, and steer it with a second input.
train: a block tested against known numbers, with a count of weights and operations; a small transformer trained on sorting or addition within a budget.
- transformer-block: put attention, a small perceptron, normalization and residual paths together, and count weights and operations · after: multi-head-attention, layer-normalization, residual-connections
- small-transformer-training: train a small transformer on a toy sequence task until it works · after: transformer-block, position-encodings, learning-rate-schedules
- network-conditioning: let a second input steer a network: by joining, by scaling its layers (adaptive normalization), or by cross-attention · after: transformer-block

## 4 — Experiments on one GPU
kind: core
needs: deep-learning/3, ml/2, probability/4
goal: fit serious training into 16 GB, adapt a large pretrained model, run an experiment whose result another person would believe, and get from a paper to a small claim of one's own.
read: Hu 2021, LoRA: Low-Rank Adaptation of Large Language Models; Dettmers 2023, QLoRA: Efficient Finetuning of Quantized LLMs; Hinton 2015, Distilling the Knowledge in a Neural Network; Keshav 2007, How to Read a Paper; Lipton 2018, Troubling Trends in Machine Learning Scholarship; Melis 2017, On the State of the Art of Evaluation in Neural Language Models; Bouthillier 2021, Accounting for Variance in Machine Learning Benchmarks; Torralba, Isola and Freeman, Foundations of Computer Vision, chapters 52 and 53.

### large-models-on-one-gpu — Large models on one GPU
goal: know memory and time before the start, make a run fit, and change a large model with few trainable weights.
train: estimates by hand, compared with a real run; on the GPU, a training that must fit a limit and still give the same gradients; adapters and a quantizer written in code.
- memory-and-compute-budget: predict the memory and the time of a training from its shapes, before starting it · after: transformer-block, adam
- memory-efficient-training: make a run fit with smaller batches that add up, recomputed layers and short numbers, and show that its result stays · after: memory-and-compute-budget, failed-run-diagnosis
- low-rank-adaptation: tune a large model through small added matrices (LoRA), and choose where and how large · after: transfer-learning, transformer-block, low-rank-approximation
- weight-quantization: store weights in 8 or 4 bits, choose the scale that limits the damage, and measure what is lost · after: memory-and-compute-budget
- knowledge-distillation: train a small network on the soft answers of a large one, and explain what these add · after: training-loop, cross-entropy-and-kl-divergence

### running-experiments — Running experiments
goal: get from a question to a table of results that answers it.
train: small networks on one GPU; a plan for an ablation, graded against a rubric before anything runs; a table of runs across seeds to judge.
- reproducible-runs: fix seeds, settings and the order of the data so that a run can be repeated, and find why two runs differ · after: training-loop
- hyperparameter-search: search within a fixed budget, at random and not on a grid, and report what was tried · after: reproducible-runs, cross-validation, learning-rate-schedules
- fair-baselines: give the old method the same data, compute and tuning as the new one, and find comparisons that did not · after: hyperparameter-search, trivial-baselines
- ablation-studies: plan runs that change one thing at a time, and say beforehand what each outcome would mean · after: fair-baselines
- seed-variance: run several seeds, report an interval, and decide whether a gain is larger than the noise · after: reproducible-runs, bootstrap, paired-comparisons

### from-paper-to-claim — From a paper to a claim
goal: take a paper apart, rebuild its main result small, and claim no more than was shown.
train: written answers on real papers and tables, graded against a rubric; on the GPU, one number of a paper on a small scale; a study of a few hours that ends in one table and one paragraph.
- critical-paper-reading: take a paper apart into claim, evidence and assumptions, and judge whether its tables carry the claim · after: fair-baselines, multiple-comparisons
- paper-reproduction: rebuild the core of a paper at a size one GPU can hold, and explain the gap to the published result · after: critical-paper-reading, memory-and-compute-budget, seed-variance
- research-questions: narrow an interest down to one guess that others have not tested, and name the cheapest result that would refute it · after: critical-paper-reading, error-analysis
- research-reports: write the question, the setup, the result with its uncertainty and the limits on one page, so that a critic finds nothing to strike · after: research-questions, ablation-studies, seed-variance

## 5 — Optimizers and scale
kind: niche
needs: deep-learning/4, linalg/3, language-models/1
goal: explain why a training is stable or fast, build an optimizer for matrices, and carry settings from small models to large ones.
read: Cohen 2021, Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability; McCandlish 2018, An Empirical Model of Large-Batch Training; Martens 2014, New insights and perspectives on the natural gradient method; Yang 2022, Tensor Programs V; Bernstein 2024, Old Optimizer, New Norm; Jordan 2024, Muon (blog post); Liu 2025, Muon is Scalable for LLM Training; Wen 2025, Fantastic Pretraining Optimizers and Where to Find Them; Qiu 2025, Hyperparameter Transfer Enables Consistent Gains of Matrix-Preconditioned Optimizers Across Scales; Dahl 2023, Benchmarking Neural Network Training Algorithms.

Open questions: why matrix-shaped steps help, and whether the gain lasts with scale; rules that carry settings over width, depth and length of training at once; optimizers for training with rewards.

### geometry-of-the-step — The geometry of the step
goal: derive an optimizer from the way it measures the size of a step, and watch the curvature it meets.
train: by hand, the best step under different norms, and the Fisher information of a model with two weights; on the GPU, small transformers with a fixed number of tokens.
- edge-of-stability: measure the largest curvature while a network trains, and see it climb to the limit that the step allows and stay there · after: lanczos-iteration, step-size-and-curvature, training-loop
- gradient-noise-scale: estimate from the noise of gradients up to which batch size more examples still save steps · after: stochastic-gradient-descent
- steepest-descent-in-a-norm: derive sign, normalized and matrix-shaped steps as the steepest under different norms · after: lagrange-multipliers, svd, adam
- natural-gradient: measure a step by how far it moves the predictions of the model, with the Fisher information as the ruler, and make this affordable by two small matrices for each layer (K-FAC) · after: steepest-descent-in-a-norm, cross-entropy-and-kl-divergence, covariance-matrix, hessian-matrix, kronecker-products
- orthogonalized-updates: write an optimizer that makes each step of a weight matrix nearly orthogonal (Muon), and compare it fairly · after: steepest-descent-in-a-norm, newton-schulz-iteration, fair-baselines

### scaling-hyperparameters — Scaling hyperparameters
goal: tune on a small model and be right on a large one.
train: on the GPU, sweeps over three widths and a prediction for a fourth; a written critique of a claimed speed-up.
- signal-size-and-width: measure how activations and their first changes grow or shrink when a network gets wider · after: vanishing-gradients, adam
- maximal-update-parametrization: derive how start and step must change with width so that every layer learns at the same pace · after: signal-size-and-width
- hyperparameter-transfer: tune on a small network, predict the best step of a larger one, and test the prediction · after: maximal-update-parametrization, hyperparameter-search, scaling-laws
- optimizer-benchmarking: judge a claimed faster optimizer: tuning, target, time measured, seeds · after: fair-baselines, seed-variance

## 6 — Interpretability
kind: niche
needs: deep-learning/4, language-models/1
goal: make a claim about what a part of a network does, and test it by changing that part.
read: Elhage 2021, A Mathematical Framework for Transformer Circuits; Elhage 2022, Toy Models of Superposition; Olsson 2022, In-context Learning and Induction Heads; Wang 2022, Interpretability in the Wild; Hewitt 2019, Designing and Interpreting Probes with Control Tasks; Zhang 2023, Towards Best Practices of Activation Patching in Language Models; Karvonen 2025, SAEBench; Sharkey 2025, Open Problems in Mechanistic Interpretability; Kornblith 2019, Similarity of Neural Network Representations Revisited; Cayco-Gajic 2026, Geometry-aware similarity metrics for neural representations.

Open questions: features that the network really uses and that are not only found by us; explanations that hold outside the inputs they were made on; whether different networks come to the same inner picture.

### features-in-activations — Features in activations
goal: find directions with a meaning, and show that they are more than an accident of the method.
train: on the GPU, small language and vision models; by hand on toy models; written objections to a claimed feature.
- probing-with-controls: read a property from activations with a small classifier, and test that the probe did not learn it by itself · after: trivial-baselines, transformer-block
- superposition: show in a toy network how more features than dimensions are stored, and when · after: gram-schmidt, hidden-representations, training-loop
- sparse-autoencoders: train a one-layer network that rebuilds activations from many rarely active parts, and weigh sparseness against what is lost · after: superposition, probing-with-controls, l1-and-l2-regularization
- representation-similarity: compare the inner pictures of two networks with a measure that ignores mere rotations · after: principal-component-analysis, kernel-methods, hidden-representations

### causal-interventions — Causal interventions
goal: show by intervention that a part causes a behavior.
train: in code, activations swapped between two runs and the effect measured; written, does the evidence support the claimed circuit?
- activation-patching: carry an activation from one run into another, and see which one brings the answer with it · after: sequence-log-probability
- induction-heads: find in a small transformer the two heads that continue a repeated pattern, and watch them form in training · after: activation-patching, small-gpt
- circuit-evaluation: check that a claimed circuit is enough, is needed, and holds on new inputs · after: activation-patching, ablation-studies
- activation-steering: change behavior by adding a direction to the activations, and measure what else changes · after: probing-with-controls, activation-patching, temperature-and-nucleus-sampling
