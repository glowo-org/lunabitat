# Probability and statistics (`probability`)

kind: foundation
serves: `rl` (expectations, Markov chains, gradients of an average), `generative` (densities, Gaussians, divergences, sampling), `ml` and `language-models` (likelihood and cross-entropy), `cv` (robust fitting, Gaussians as blobs of a scene), and every experiment in every subject (intervals, tests).
aim: compute with distributions, above all with Gaussians; fit them by likelihood; measure the distance between two of them; estimate expectations and their gradients from samples; and say honestly how sure a measured number is.

Four core stages, each cut for what waits behind it. Stage 1 is enough for the first stage of `rl`. Stage 2 is the Gaussian, which carries most of `generative`; principal components stand there too, beside the covariance matrix whose eigenvectors they are. Stage 3 is what learning takes from probability: likelihood, divergence, and the gradient of an average. It opens `generative`. Stage 4 is experiments and chains: the statistics of an experiment, and samples drawn by walking.

What is true of a given distribution stands here. As soon as the distribution has to be learned from data, it belongs to `generative`; as soon as someone chooses the actions, to `rl`. The statistics of research craft have their home in stage 4; the rest of the craft is in `deep-learning`, stage 4.

Left out on purpose: measure theory, counting puzzles, classical tests by name (t, chi-square), Bayesian inference beyond the Gaussian case, time series, causal inference.

## 1 — Chance and expectation
kind: core
needs: none
goal: turn a story about chance into a computation by hand, and check it by simulation.
read: Blitzstein and Hwang, Introduction to Probability (2nd edition), chapters 1 to 4 and 9.

### events-and-conditioning — Events and conditional probability
goal: update a probability when something becomes known, without being fooled.
train: by hand on dice, cards and tests for a disease, with numbers typed in; a simulation that must agree with the hand answer.
gate: events-gate
- probability-of-events: compute the probability of an event by listing cases and by the sum and complement rules
- conditional-probability: shrink the world to what is known, and compute in the smaller world · after: probability-of-events
- bayes-rule: split a probability over cases, and turn "how likely is this sign, given the cause" into "how likely is the cause, given this sign" · after: conditional-probability
- independence: tell independent, dependent, and independent once a third thing is known apart, and multiply only when it is allowed · after: conditional-probability

### random-variables — Random variables and expectation
goal: summarize a random quantity by its mean and spread, and estimate both from samples.
train: expectations and variances by hand; functions that sample and estimate, judged by how close they come with a given number of samples.
- discrete-distributions: choose between Bernoulli, binomial, geometric and categorical variables for a story, and work with their tables · after: independence
- expectation: average a random quantity or a function of it, and use that averages add even for dependent ones · after: discrete-distributions
- variance: measure spread, and say how it changes under scaling, adding and averaging · after: expectation
- conditional-expectation: average given what is known, and average those averages back to the whole · after: expectation
- monte-carlo-simulation: draw from a table of probabilities, and estimate a mean by simulation, with an error that falls like one over the root of the number of samples · after: variance

## 2 — Densities and Gaussians
kind: core
needs: probability/1, calculus/2
goal: compute with continuous variables and with several variables at once; draw, map, add and condition a Gaussian in any dimension.
read: Blitzstein and Hwang, Introduction to Probability, chapters 5, 7, 8 and 10; Deisenroth, Faisal and Ong, Mathematics for Machine Learning, chapters 6 and 10.

### continuous-distributions — Continuous distributions
goal: work with a density as one works with a table of probabilities.
train: integrals by hand for simple densities; samplers in code, checked against the target by a histogram.
- density-and-cdf: get probabilities, means and variances of a continuous variable from its density and from its running total · after: variance, definite-integrals
- gaussian-distribution: standardize a Gaussian, and read probabilities and typical ranges off it · after: density-and-cdf
- inverse-transform-sampling: turn uniform random numbers into samples of any given distribution · after: density-and-cdf, monte-carlo-simulation
- change-of-variables-for-densities: find the density of y = g(x) in one dimension, and in several with the determinant of a Jacobian · after: density-and-cdf, change-of-variables-in-integrals

### joint-distributions — Joint distributions
goal: describe how variables depend on each other, and what averaging many of them does.
train: tables and simple joint densities by hand; a simulation of the mean of n samples.
- joint-and-marginal-distributions: go between a joint distribution, its marginals and its conditionals, for tables and for densities · after: density-and-cdf, conditional-expectation, multiple-integrals
- covariance-and-correlation: measure how two variables move together, and see that zero correlation is not independence · after: joint-and-marginal-distributions
- central-limit-theorem: predict how the mean of n samples settles (the law of large numbers), how fast, and that it becomes Gaussian · after: gaussian-distribution, monte-carlo-simulation

### covariance-and-principal-components — Covariance and principal components
goal: read the shape of a cloud of points, compress it along its main directions, and measure distances in units of its spread.
train: small clouds by hand, with the ellipse to draw; small images and features in code, judged by what is left after rebuilding.
gate: pca-gate
- covariance-matrix: compute how several numbers vary together, and how this changes under a matrix · after: covariance-and-correlation, quadratic-forms
- principal-component-analysis: find the directions in which data vary most, keep the first few, rebuild, and choose how many to keep · after: covariance-matrix, low-rank-approximation
- whitening: turn a tilted cloud into a round one, and measure distances in units of its spread (Mahalanobis) · after: covariance-matrix, change-of-basis

### gaussian-vectors — The multivariate Gaussian
goal: handle a Gaussian in any dimension as easily as a number.
train: by hand in two dimensions (ellipses, conditionals); sampling and conditioning in code, checked by the statistics of the samples.
- multivariate-gaussian: write the density of a tilted Gaussian cloud, and draw its ellipses from the covariance matrix · after: whitening, gaussian-distribution, change-of-variables-for-densities
- maps-and-sums-of-gaussians: sample any Gaussian by sending a round cloud through a matrix, such as the Cholesky factor of its covariance, add independent ones, and collapse a chain of small noises into one · after: multivariate-gaussian
- gaussian-conditioning: find the distribution of a clean value from its noisy copy, and of one part of a Gaussian from another · after: multivariate-gaussian, bayes-rule
- gaussians-in-high-dimension: say where the mass of a Gaussian lies in a thousand dimensions, and why the midpoint of two samples is no typical sample · after: multivariate-gaussian, central-limit-theorem

## 3 — Likelihood, divergence and gradients of an expectation
kind: core
needs: probability/2
goal: fit a distribution to data by likelihood, measure in bits or nats how far one distribution is from another, and change a distribution so that an average under it grows.
read: Deisenroth, Faisal and Ong, Mathematics for Machine Learning, chapter 8, the section on parameter estimation; MacKay, Information Theory, Inference, and Learning Algorithms (free online), chapter 2; Mohamed 2019, Monte Carlo Gradient Estimation in Machine Learning.

### likelihood — Likelihood and estimation
goal: turn "which parameters fit this data best?" into a calculation, and judge the estimator that comes out.
train: estimators derived by hand and typed as formulas; simulations that measure how wrong and how shaky they are.
- maximum-likelihood: write the log-likelihood of data, and find the parameters that make it largest · after: gaussian-distribution, minima-and-maxima, exponentials-and-sigmoid
- maximum-a-posteriori: join a prior with the data, find the likeliest parameters, watch the data win as they grow, and read the squared loss as a Gaussian likelihood and the ridge price as a Gaussian prior · after: maximum-likelihood, bayes-rule, regularized-least-squares
- bias-and-variance-of-estimators: tell an estimator that is wrong on average from one that merely jumps around · after: maximum-likelihood

### entropy-and-divergence — Entropy and divergence
goal: measure uncertainty, and the distance from one distribution to another, in one currency.
train: by hand on small tables and on Gaussians; in code, one hump fitted to two humps with each direction of the divergence.
- entropy: measure the uncertainty of a distribution as the shortest average length of a code, and how much one variable tells about another (mutual information) · after: joint-and-marginal-distributions, exponentials-and-sigmoid
- cross-entropy-and-kl-divergence: compute the price of using one distribution in place of another, and see the first as the average negative log-likelihood · after: entropy, maximum-likelihood
- forward-and-reverse-kl: predict which direction of the divergence covers all humps and which picks one · after: cross-entropy-and-kl-divergence
- gaussian-kl-divergence: compute the divergence between two Gaussians by formula · after: cross-entropy-and-kl-divergence, multivariate-gaussian
- jensens-inequality: say on which side the average of a curved function falls, and turn this into a bound on the log of an average · after: expectation, convex-functions

### monte-carlo-estimators — Monte Carlo estimators and their gradients
goal: estimate an expectation from the samples at hand, and its gradient, with as little noise as possible.
train: estimators in code, judged by their error at a fixed number of samples; by hand on a coin; the noise of several estimators of one gradient compared.
- importance-sampling: estimate under one distribution with samples from another, and see from the weights when it fails · after: monte-carlo-simulation, density-and-cdf
- score-function-estimator: estimate the gradient of an average through the log-probability of the samples, even when the inside is a black box · after: monte-carlo-simulation, softmax-and-log-sum-exp
- reparameterization-trick: write a sample as a smooth function of fixed noise, so that the gradient passes through it, and compare the noise · after: score-function-estimator, maps-and-sums-of-gaussians, multivariable-chain-rule
- control-variates: lower the noise of an estimate by subtracting something whose average is known · after: monte-carlo-simulation, covariance-and-correlation

## 4 — Statistics of experiments and Markov chains
kind: core
needs: probability/3
goal: put an honest interval on any number that an experiment gives, say whether A is really better than B, and draw samples from a density that is known only up to a factor.
read: Wasserman, All of Statistics, the chapters on the bootstrap and on hypothesis testing; Miller 2024, Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations; Blitzstein and Hwang, Introduction to Probability, chapters 11 and 12.

### statistics-of-experiments — The statistics of experiments
goal: say how sure a measured number is, and compare two systems without fooling anyone, oneself first.
train: tables of results from real-looking experiments; code for the intervals; a written verdict that claims no more than the data allow.
- confidence-intervals: put an error bar on a mean or an accuracy, say what it does and does not mean, and how many more samples halve it · after: central-limit-theorem, bias-and-variance-of-estimators
- bootstrap: get an interval for any metric by resampling the right unit · after: confidence-intervals
- hypothesis-tests: test by shuffling the labels whether a difference could be chance, and read a p-value without overclaiming · after: confidence-intervals
- paired-comparisons: compare two systems on the same items or seeds, and see how much sharper this is · after: hypothesis-tests, covariance-and-correlation
- multiple-comparisons: recognize a winner by luck when many were tried, and correct for it · after: hypothesis-tests

### markov-chain-monte-carlo — Markov chains and sampling
goal: describe a process that forgets all but its present state, say where it settles, and use this to sample.
train: chains with two and three states by hand; samplers in code on densities with several humps; a chain that looks converged and is not, to diagnose.
- markov-chains: write a chain as a matrix of transition probabilities, get its distribution after n steps, and the probability of a whole path as a product · after: conditional-probability, matrix-multiplication
- stationary-distributions: find where a chain spends its time in the long run, and how fast it forgets its start · after: markov-chains, power-iteration
- metropolis-hastings: build a walk whose long-run visits follow any given density, by accepting moves with the right probability · after: stationary-distributions, density-and-cdf
- score-of-a-density: compute the slope of a log-density, and see that it needs no normalizing constant · after: multivariate-gaussian
- langevin-dynamics: sample by climbing the slope of the log-density with just enough noise · after: metropolis-hastings, score-of-a-density, gradient-descent

## 5 — Sampling from unnormalized targets
kind: deep
needs: probability/4, generative/2, rl/3
goal: draw samples from a target that is given only as an energy or a reward, by reweighted particles or by a trained sampler, and find out which parts of it are missed.
read: Blei 2016, Variational Inference: A Review for Statisticians; Bengio 2021, GFlowNet Foundations; Singhal 2025, A General Framework for Inference-time Scaling and Steering of Diffusion Models; Skreta 2025, Feynman-Kac Correctors in Diffusion; Zhao 2024, Probabilistic Inference in Language Models via Twisted Sequential Monte Carlo; Havens 2025, Adjoint Sampling; Blessing 2024, Beyond ELBOs.

Open questions: samplers that learn from an energy alone and do not lose modes; how much steering at inference can replace training with a reward; honest tests when nobody has true samples.

### sequential-monte-carlo — Sequential Monte Carlo and steering
goal: carry a crowd of samples from an easy distribution to a hard one, and steer a generator by choosing among its samples.
train: by hand, best-of-n on a table of four answers; in code on densities with several humps; on the GPU, a small diffusion or language model steered toward a reward without training it.
- annealed-importance-sampling: walk from an easy density to a hard one in small steps, and keep the weights that correct the walk · after: metropolis-hastings
- particle-resampling: drop and copy weighted walkers so that the weights do not collapse, and see the price in variety · after: annealed-importance-sampling
- best-of-n-policy: compute how far best-of-n moves from the base model, and what it earns for that · after: kl-regularized-optimum, best-of-n-sampling
- reward-steered-sampling: steer a pretrained generator toward a reward with particles, and compare with best-of-n at equal cost · after: particle-resampling, ancestral-sampling, best-of-n-policy

### learned-samplers — Learned samplers
goal: train a model to draw from a target that is given only as a score of single points.
train: in code on known targets in two to ten dimensions, where missed humps can be counted; a written critique of a sampler's results.
- variational-inference: fit a simple distribution to a hard one by a divergence, and name what this direction of it ignores · after: forward-and-reverse-kl, reparameterization-trick
- diffusion-samplers: train a drift so that noise ends in the target, from the energy alone · after: variational-inference, euler-maruyama, denoising-score-matching
- generative-flow-networks: train a step-by-step builder that makes objects as often as their reward says · after: kl-regularized-optimum, markov-chains
- missed-mode-tests: find out that a sampler misses parts of the target when no true samples are at hand · after: annealed-importance-sampling, variational-inference

## 6 — The statistics of evaluation
kind: niche
needs: probability/4, language-models/2
goal: design a measurement of a large model that is cheap, has an honest error bar, and measures what it claims to measure.
read: Miller 2024, Adding Error Bars to Evals; Angelopoulos 2023, Prediction-Powered Inference; Polo 2024, tinyBenchmarks; Biderman 2024, Lessons from the Trenches on Reproducible Evaluation of Language Models; Bean 2025, Measuring what Matters: Construct Validity in Large Language Model Benchmarks; Jiang 2026, Can We Trust Item Response Theory for AI Evaluation?; Messing 2026, Hidden Measurement Error in LLM Pipelines.

Open questions: when a model of item difficulty can be trusted; how to use a model as judge without taking over its errors; what a benchmark score says about anything outside the benchmark.

### sources-of-noise — Sources of noise in a score
goal: find the sources of noise in a score, and spend the next evaluation where it helps most.
train: tables of answers of many models to many items; code for intervals and difficulty models; simulated peeking that must not be fooled.
- clustered-standard-errors: give the right error bar when items come in groups, as questions on one text do · after: bootstrap
- variance-components: split the spread of a score into items, prompts, sampling and judge, and say which to repeat · after: clustered-standard-errors, benchmark-scoring
- item-response-theory: estimate how hard items are and how able models are from one table, and test whether the model fits · after: logistic-regression, maximum-likelihood
- sequential-testing: look at results while they come in, and stop early without raising false alarms · after: multiple-comparisons

### imperfect-judges — Imperfect judges and cheap labels
goal: get valid conclusions out of cheap, biased labels.
train: code on tables with human and model labels; a written critique of a benchmark: what does it claim, what does it measure?
- inter-rater-agreement: measure how far two judges agree beyond chance, and correct a score for a judge's known errors · after: llm-as-a-judge, bayes-rule
- prediction-powered-inference: join a few true labels with many model labels into an interval that is still valid · after: inter-rater-agreement, bootstrap, control-variates
- conformal-prediction: give answers as sets that contain the truth as often as promised · after: probability-calibration
- benchmark-validity: say what a benchmark claims to measure, what it does measure, and which test would tell the two apart · after: benchmark-contamination, variance-components
