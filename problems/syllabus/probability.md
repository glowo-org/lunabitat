# Probability and statistics (`probability`)

DRAFT for the owner's review (W-026, job 4).

What CV needs of probability (D-016): noise and how to average it away, why a loss is what it is, how much to believe a detector, and whether a new model is really better. Left out on purpose: combinatorics puzzles, measure theory, and the catalogue of tests and distributions of a statistics course.

Reading for the whole subject: Blitzstein and Hwang, *Introduction to Probability* (free, https://projects.iq.harvard.edu/stat110); MIT 18.05 *Introduction to Probability and Statistics* (https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/); Murphy, *Probabilistic Machine Learning: An Introduction* (free, https://probml.github.io/pml-book/book1.html).

## events — Events and conditional probability

goal: work out how likely an event is, alone, together with others, and once something else is known.
read: Blitzstein and Hwang, chapters 1 and 2; 3Blue1Brown, "Bayes theorem".

- probability-rules: outcomes and events; "not", "or" and "and"
- independence: multiplying probabilities, and the chance of at least one success in n tries · after: probability-rules
- conditional-probability: the chance of one event among the cases of another · after: probability-rules
- bayes-rule: turning a condition round; why a good detector of a rare thing is mostly wrong · after: conditional-probability

## random-variables — Random numbers

goal: describe a random number by its distribution, its mean and its spread, and say what adding and averaging do to them.
read: Blitzstein and Hwang, chapters 3 to 5 and 7; MIT 18.05, classes 4 to 7.

- distribution: probabilities of values, densities as areas, and the cumulative curve · after: probability-rules
- expectation: the mean of a random number and of a sum; the mean of a function of it · after: distribution
- variance-rules: the variance of a scaled number and of a sum; why the mean of n readings has 1/√n of the noise · after: expectation, independence
- joint-distribution: two numbers at once: margins, conditions, covariance and correlation · after: expectation, conditional-probability

## models — The distributions that come back

goal: know which distribution a count, a photon or a sum of many small errors follows, and compute with it.
read: Blitzstein and Hwang, chapters 3 to 5, 7 and 10; 3Blue1Brown, "But what is the Central Limit Theorem?".

- binomial: how many of n tries succeed · after: variance-rules
- poisson: counts of rare arrivals; photon noise, whose variance is its mean · after: binomial
- gaussian-distribution: the bell curve, standard units, and why sums of small errors end up in it · after: variance-rules
- multivariate-gaussian: a mean and a covariance matrix; its ellipses, and what one coordinate says of another · after: gaussian-distribution, joint-distribution, whitening

## estimation — Estimating from data

goal: turn a model of the noise into a rule for the best guess, and say how far the guess may be off.
read: MIT 18.05, classes 10 to 15; Murphy, chapter 4.

- estimator: a guess computed from data, its bias and its spread; why one divides by n − 1 · after: variance-rules
- maximum-likelihood: the parameters that make the data most likely; Gaussian noise gives least squares · after: estimator, gaussian-distribution, derivative-rules
- map-estimate: a prior belief as a penalty; a Gaussian prior gives ridge regression · after: maximum-likelihood, bayes-rule, regularized-least-squares
- robust-estimation: medians, heavy tails and losses that an outlier cannot pull · after: maximum-likelihood

## information — Information

goal: measure in bits how uncertain a guess is and how far two distributions are apart, and see the loss of a classifier in it.
read: Murphy, chapter 6; MacKay, *Information Theory, Inference, and Learning Algorithms* (free, https://www.inference.org.uk/mackay/itila/), chapters 2 and 8.

- entropy: the mean surprise of a distribution · after: expectation
- cross-entropy: the price of believing the wrong distribution; the KL divergence, and the log loss · after: entropy
- mutual-information: what one image says about another · after: entropy, joint-distribution

## evidence — Is the difference real?

goal: say whether a new method is better than the old one, or only lucky on these images.
read: MIT 18.05, classes 17 to 24.

- confidence-interval: a range for a measured accuracy, and how it shrinks with more images · after: estimator, gaussian-distribution
- bootstrap: the spread of any score by drawing the test set again · after: confidence-interval
- hypothesis-test: p-values, and comparing two models on the same images · after: confidence-interval

## state — Following a state over time

goal: join a prediction and a noisy measurement into a better guess than either, frame after frame.
read: Labbe, *Kalman and Bayesian Filters in Python* (free, https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python); Thrun, Burgard and Fox, *Probabilistic Robotics*, chapters 2 and 3.

- sensor-fusion: joining two noisy readings, each weighted by how much it can be trusted · after: map-estimate
- motion-model: a state with a position and a speed, moved by a matrix, whose uncertainty grows · after: multivariate-gaussian, matrix-product
- kalman-filter: predict, compare, correct · after: sensor-fusion, motion-model
