# Machine learning (`ml`)

kind: foundation
serves: every destination, as the place where one learns to fit, to test honestly and to find out why a model fails; `deep-learning`, as its simplest case; `generative`, for mixtures and hidden causes.
aim: set up a learning problem so that its final number can be trusted, fit and judge linear models from scratch, and find structure where nobody has written labels.

The border with `deep-learning`: here stands what is true of any model, tried on models that train in seconds. A hidden layer or a GPU makes it `deep-learning`. Stage 1 is the learning problem on linear models; it asks only for the first stages of three foundations, so that a first network comes early. Stage 2 finds clusters and hidden causes, chooses between models, and asks when a score can be believed. The branches ask why learning works at all, and what the data have to do with it. The craft of experiments is in `deep-learning`, stage 4, since there is nothing worth claiming before.

Left out on purpose: decision trees and ensembles, support vector machines and naive Bayes (they are in Bits & Bobs, since no destination builds on them), feature engineering, recommender systems. Principal components are in `probability`, beside the covariance matrix; there too a loss is read as a likelihood, and a price on the weights as a prior.

## 1 — Learning from data with linear models
kind: core
needs: linalg/1, calculus/1, probability/1
goal: take a table of data, split it honestly, fit a linear model for numbers or classes from scratch, and judge it with the right metric against a trivial baseline.
read: James, Witten, Hastie, Tibshirani and Taylor, An Introduction to Statistical Learning (free online), chapters 2 to 4; Prince, Understanding Deep Learning (free online), chapters 2 and 5.

### learning-problem — The learning problem
goal: say what is learned from what, and how one will know whether it worked.
train: small data sets in code; a pipeline with a planted mistake to be found; curves of training and validation error to be read.
- train-validation-test-split: divide data for fitting, choosing and the last test, and find where an answer has leaked from one part into another
- loss-functions: write a learning task as a model, a loss and an average over the data, and say which errors a squared, an absolute and a logarithmic loss punish · after: expectation, exponentials-and-sigmoid
- nearest-neighbors: predict by the most alike examples, and see what the distance and the number of neighbors change · after: dot-product, train-validation-test-split
- overfitting: tell from training and validation error whether a model is too simple or too free · after: train-validation-test-split, loss-functions
- trivial-baselines: work out what a model without any skill would score, before praising one · after: loss-functions

### linear-regression-models — Linear regression
goal: fit a weighted sum to data by descent, and keep it from overfitting.
train: gradients by hand, typed as formulas; training loops in code, judged by the error on hidden points within a number of steps.
- linear-regression: predict with a weighted sum, derive the gradient of its loss, and fit it by descent with scaled inputs · after: loss-functions, gradient-descent, matrix-vector-product
- stochastic-gradient-descent: learn from small random batches, and see how batch size and step trade noise for speed · after: linear-regression, monte-carlo-simulation
- feature-maps: let a linear model fit curves by feeding it powers, bumps or one-hot codes of the input · after: linear-regression
- l1-and-l2-regularization: shrink the weights with a price on their squares or on their sizes, see which one sets weights to zero, and choose the price on validation data · after: feature-maps, overfitting

### linear-classification — Linear classification
goal: predict a class with a probability, and measure how good the prediction is.
train: losses and gradients by hand; a digit classifier in code that must beat a given accuracy; metrics computed from a list of scores.
- logistic-regression: turn a score into a probability, train it on the log-loss, and draw the border between the classes · after: linear-regression, vector-projection
- softmax-regression: do the same for many classes, with the cross-entropy loss and a gradient that is prediction minus target · after: logistic-regression, softmax-and-log-sum-exp
- confusion-matrix: count true against predicted classes, and get accuracy, precision, recall and F1 from the table · after: train-validation-test-split
- precision-recall-curves: compute hits and false alarms at each threshold, and choose the curve and the threshold that fit the question, also when one class is rare · after: confusion-matrix, logistic-regression

## 2 — Clusters, model selection and reliability
kind: core
needs: ml/1, probability/3
goal: find groups in data without labels, choose a model without touching the test set, and say when a score can be believed.
read: Deisenroth, Faisal and Ong, Mathematics for Machine Learning, chapter 11; Bishop, Pattern Recognition and Machine Learning, chapter 9; An Introduction to Statistical Learning, chapter 5; Guo 2017, On Calibration of Modern Neural Networks.

### clusters-and-mixtures — Clusters, mixtures and kernels
goal: summarize data by groups, by hidden causes or by likeness.
train: one round of a mixture fit on five points by hand; in code from scratch on small images and clouds of points, judged by the error of rebuilding or by likelihood.
- k-means: group points around centers, by assigning and averaging in turns, and see how the start and the number of groups change the answer · after: dot-product, loss-functions
- gaussian-mixture-models: model data as a few Gaussian humps, sample from them, and compute how much each hump answers for a point · after: k-means, multivariate-gaussian, bayes-rule
- expectation-maximization: fit such a mixture when nobody says which point belongs where, by guessing and refitting in turn · after: gaussian-mixture-models, maximum-likelihood
- kernel-methods: predict and estimate a density by a likeness function (a kernel) in place of features, and choose its width · after: nearest-neighbors, l1-and-l2-regularization, gaussian-distribution

### model-selection-and-reliability — Choosing a model, and trusting it
goal: choose a model with evidence, and find out where it breaks.
train: errors split into bias and variance by hand; cross-validation and calibration in code; a written diagnosis of a model from its errors on named groups.
- cross-validation: choose a setting when data are few, and know why the winner's score is too good · after: l1-and-l2-regularization
- learning-curves: plot the error against the amount of data, split it into being wrong and being shaky (bias and variance), and say whether more data or a freer model will help · after: overfitting, bias-and-variance-of-estimators
- probability-calibration: test whether "80 percent sure" is right in 80 percent of cases, and repair it with one number · after: softmax-regression
- error-analysis: find the groups of inputs on which a model fails, and turn them into a guess that can be tested · after: confusion-matrix
- distribution-shift: tell a change of inputs from a change of class shares, and predict what each does to a score · after: error-analysis, bayes-rule

## 3 — Why learning generalizes
kind: deep
needs: ml/2, deep-learning/3
goal: explain when a model that could memorize its data still does well on new data, and test such an explanation by experiment.
read: Bach, Learning Theory from First Principles (free draft online); Zhang 2016, Understanding deep learning requires rethinking generalization; Belkin 2018, Reconciling modern machine learning practice and the bias-variance trade-off; Hastie 2019, Surprises in High-Dimensional Ridgeless Least Squares Interpolation; Jacot 2018, Neural Tangent Kernel; Chizat 2018, On Lazy Training in Differentiable Programming; Power 2022, Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets; Simon 2026, There Will Be a Scientific Theory of Deep Learning.

Open questions: a theory that predicts the learning curve of a real network before it is trained; what a network learns that no fixed kernel can; which simple models are true to large ones.

### generalization-bounds — Learning theory
goal: get a promise about the error on new data, and see how far it is from the truth.
train: by hand for small sets of rules; in code, how well a class of models fits random labels.
- hoeffding-inequality: compute how many samples guarantee a wanted precision without knowing the distribution · after: monte-carlo-simulation, exponentials-and-sigmoid
- uniform-convergence: bound the test error of the best of many rules, and see the price of having had a choice · after: hoeffding-inequality, overfitting
- rademacher-complexity: measure the freedom of a class of models by how well it fits pure noise · after: uniform-convergence, mlp-forward-pass

### overparameterization — Overparameterized models
goal: explain why the larger model can do better, though both fit the data perfectly.
train: in code on linear, random-feature and small transformer models that train in minutes; a written check of a theory's prediction against a run.
- minimum-norm-interpolation: show that descent from zero finds the smallest of all perfect fits · after: pseudoinverse, linear-regression
- double-descent: produce the peak of the error where weights equal data, explain it by small eigenvalues, and remove it · after: minimum-norm-interpolation, learning-curves, covariance-matrix
- neural-tangent-kernel: approximate a wide network by its slopes at the start, and predict its training · after: kernel-methods, weight-initialization, chain-rule-with-jacobians
- feature-learning-tests: tell whether a network has learned new features or only reweighted those of its start · after: neural-tangent-kernel, hidden-representations
- grokking: reproduce generalization that comes long after memorizing, and follow a measure of its progress · after: small-transformer-training, regularization-of-networks

## 4 — Data attribution and curation
kind: niche
needs: ml/2, calculus/4, language-models/2
goal: say which data made a model behave as it does, choose better data at a fixed budget, and foresee what happens when models learn from models.
read: Koh 2017, Understanding Black-box Predictions via Influence Functions; Park 2023, TRAK; Sorscher 2022, Beyond neural scaling laws; Penedo 2024, The FineWeb Datasets; Li 2024, DataComp-LM; Shumailov 2023, The Curse of Recursion; Gerstgrasser 2024, Is Model Collapse Inevitable?

Open questions: attribution that is right for large models and not only fast; selection rules that beat chance at scale; how to mix synthetic with real data.

### data-attribution — Data attribution
goal: name the training examples behind an answer, and prove it by training again.
train: in code on models small enough to be trained a hundred times; the judge compares the predicted with the true effect of leaving data out.
- leave-one-out-retraining: measure the true effect of examples by training many times without them · after: seed-variance
- influence-functions: predict this effect from gradients and curvature, without training again · after: leave-one-out-retraining, implicit-function-gradients
- scalable-data-attribution: do it for larger models with shrunk gradients, and score it against the truth · after: influence-functions, sequence-log-probability

### data-curation — Data curation
goal: filter, select, mix and generate data, and show a gain that is not chance.
train: a fixed training budget and a free choice of data, judged by the trained model; a written critique of a claimed gain.
- near-duplicate-detection: find texts or images that are almost the same among very many, by small fingerprints, within a time limit · after: nearest-neighbors, benchmark-contamination
- quality-filtering: train a small filter that keeps useful text or images, and see what else it throws away · after: precision-recall-curves, near-duplicate-detection
- data-pruning: drop examples by a score, and compare with dropping at random at equal cost · after: leave-one-out-retraining, fair-baselines
- data-mixing: choose the shares of several sources from small runs, and test the choice in a larger one · after: scaling-laws, quality-filtering
- model-collapse: train generations of a model on their own samples, find what vanishes first, and find a mix that prevents it · after: small-gpt, distribution-shift
