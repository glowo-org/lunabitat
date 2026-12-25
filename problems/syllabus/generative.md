# Generative modeling (`generative`)

kind: destination
aim: train models that draw new samples from a distribution known only through data, steer them, adapt the large ones within one GPU, and judge their samples without being fooled.

The road leads quickly to diffusion and flow models, since research stands there now. The older families are taken as far as today's papers use them: likelihood models (images as tokens), the variational autoencoder (codes for images), the adversarial loss (sharp codes, few steps). Images are the main material, points in the plane the main tool for understanding. The core works with discrete steps, with ordinary differential equations and with one fact about noise: that it can be traded for drift. The theory of stochastic differential equations is a branch.

Left out on purpose: generating videos, learned worlds, sound, objects in three dimensions, molecules; normalizing flows (in Bits & Bobs); energy-based models as a family; the history of adversarial architectures. Training a generator with rewards is `rl`, stage 5; language by diffusion is `language-models`, stage 4; restoring images is `signals`, stage 3.

## 1 — Learning a distribution
kind: core
needs: probability/3, ml/2, deep-learning/1
goal: train a first small generator of each main kind, and measure what it does well and badly.
read: Prince, Understanding Deep Learning, chapters 14, 15 and 17; Kingma 2013, Auto-Encoding Variational Bayes; Goodfellow 2014, Generative Adversarial Networks; Theis 2015, A note on the evaluation of generative models; Heusel 2017, GANs Trained by a Two Time-Scale Update Rule; Kynkäänniemi 2019, Improved Precision and Recall Metric for Assessing Generative Models.

### likelihood-models — Autoregressive and latent-variable models
goal: fit a generator by likelihood: exactly, when it writes a sample part by part, or through a bound, when it draws a hidden code and turns it into an image.
train: the bound for a tiny model by hand; on the GPU, small black-and-white images, digits or clothes, judged by likelihood on held-out data; runs in which the code is ignored, to be repaired.
- autoregressive-models: predict each part of a sample from those before it, get an exact likelihood, and pay with slow drawing · after: maximum-likelihood, training-loop
- autoencoders: squeeze images through a short code, and see why drawing random codes does not give images · after: principal-component-analysis, training-loop, hidden-representations
- evidence-lower-bound: bound the likelihood of a sample with hidden causes, and split the bound into fit and price of the code · after: expectation-maximization, jensens-inequality, cross-entropy-and-kl-divergence
- variational-autoencoders: train an encoder and a decoder with this bound, draw new images, and notice when the decoder no longer listens to the code (posterior collapse) · after: evidence-lower-bound, autoencoders, reparameterization-trick, gaussian-kl-divergence

### adversarial-learning — Adversarial training
goal: train a generator against a network that learns to tell its samples from data.
train: the best critic for two small tables by hand; the game on points in the plane, where every failure can be seen; curves of an unstable run to diagnose.
- density-ratio-estimation: train a classifier between two sets of samples, and read from it how much likelier one is than the other · after: logistic-regression, bayes-rule
- generative-adversarial-networks: train a generator against such a classifier, and keep the game stable by the choice of loss and a penalty on the critic's slope · after: density-ratio-estimation, adam
- mode-collapse: show a generator that covers only part of the data, and trace it to the game · after: generative-adversarial-networks, forward-and-reverse-kl

### evaluating-generators — Evaluating generators
goal: measure likelihood, quality, variety and novelty apart, and know how each number can be fooled.
train: metrics in code from given features, checked by tests; sets of samples with a planted fault, to be told from the numbers; a written critique of a table.
- likelihood-versus-sample-quality: show by examples that a high likelihood and good samples do not imply each other · after: autoregressive-models, cross-entropy-and-kl-divergence, gaussians-in-high-dimension
- frechet-inception-distance: compare the features of real and generated images by two fitted Gaussians (FID), and show how sample size and features move the number · after: multivariate-gaussian, bias-and-variance-of-estimators
- precision-and-recall-of-generators: measure apart how many samples look real and how much of the real is covered · after: nearest-neighbors, confusion-matrix
- memorization-tests: find out whether a generator repeats its training images · after: precision-and-recall-of-generators

## 2 — Diffusion and flow matching
kind: core
needs: generative/1, calculus/3, deep-learning/3
goal: derive, train and sample diffusion and flow models on small images, steer them toward a class, and move freely between the noise, the score and the velocity.
read: Nakkiran 2024, Step-by-Step Diffusion: An Elementary Tutorial; Holderrieth 2025, An Introduction to Flow Matching and Diffusion Models; Lai 2025, The Principles of Diffusion Models; Ho 2020, Denoising Diffusion Probabilistic Models; Song 2020, Denoising Diffusion Implicit Models; Karras 2022, Elucidating the Design Space of Diffusion-Based Generative Models; Lipman 2022, Flow Matching for Generative Modeling; Ho 2022, Classifier-Free Diffusion Guidance.

### denoising-diffusion — Denoising diffusion
goal: destroy data with noise in a known way, train one network to undo it at all noise levels, and turn noise into an image with it.
train: by hand on one number; in code on points in the plane; then on the GPU on small images, judged by the quality of the samples.
- forward-noising-process: jump to any noise level in one formula, and read how much of the signal is left · after: maps-and-sums-of-gaussians, markov-chains
- denoiser-as-conditional-mean: see that the best denoiser returns the average of all clean images that fit the noisy one, hence the blur at high noise · after: forward-noising-process, gaussian-conditioning
- noise-prediction-training: train a U-shaped network that is told the noise level, with a random level for each image · after: denoiser-as-conditional-mean, u-net, network-conditioning, weight-averaging
- prediction-targets: go between predicting the noise, the image and the velocity, and see which noise levels each one stresses · after: noise-prediction-training
- ancestral-sampling: walk back from noise to an image in small random steps · after: noise-prediction-training

### score-and-samplers — The score and the samplers
goal: read a denoiser as an arrow that points toward the data, and choose the sampler for a fixed budget.
train: the score of two points and of Gaussians by hand; samplers in code on points in the plane, where the paths can be drawn; quality drawn against the number of steps.
- denoising-score-matching: get the slope of the log-density of noisy data from the output of a denoiser (Tweedie's formula), and show why that is allowed · after: denoiser-as-conditional-mean, score-of-a-density
- deterministic-sampling: sample the same model without noise, by following a differential equation with the same density at every time · after: ancestral-sampling, denoising-score-matching, sde-and-ode-with-equal-marginals
- stochastic-samplers: put noise back into such a sampler, as much as one likes, and see when it repairs errors and when it only costs steps · after: deterministic-sampling
- sampler-steps-and-quality: choose the solver, the number and the spacing of steps, and predict where the error arises · after: deterministic-sampling, heun-method, frechet-inception-distance

### flow-matching — Flow matching
goal: learn a field of velocities that carries noise to data, and see that it is the same model in other clothes.
train: velocities on a pair of points by hand; a flow model on points in the plane and on small images; one trained model sampled through the sampler of another view.
- conditional-flow-matching: train a velocity field on straight lines between noise and data, and sample by following it · after: noise-prediction-training, euler-method
- marginal-velocity: show that the learned field is the average of the lines through a point, so that its paths bend, and that it still carries noise to data · after: conditional-flow-matching, continuity-equation
- diffusion-flow-equivalence: convert between noise, score and velocity and between schedules, and so run one model with the sampler of another · after: marginal-velocity, prediction-targets, denoising-score-matching

### guidance — Conditioning and guidance
goal: get the kind of image that was asked for, and know the price.
train: guidance on two Gaussians by hand; on the GPU, small images with labels; curves of quality against variety.
- conditional-denoising: train one denoiser that works with and without a label · after: noise-prediction-training
- classifier-free-guidance: push samples toward the label, by Bayes' rule on scores, with the difference of the two predictions · after: conditional-denoising, denoising-score-matching
- guidance-trade-off: draw quality against variety over strength and noise level, and choose where to push · after: classifier-free-guidance, precision-and-recall-of-generators

## 3 — Latents, transformers and tokens
kind: core
needs: generative/2, signals/2
goal: build a small generator in a compressed space, with a transformer and with the noise set for the size of the image, and compare it with one that writes images as tokens.
read: Rombach 2021, High-Resolution Image Synthesis with Latent Diffusion Models; Zhang 2018, The Unreasonable Effectiveness of Deep Features as a Perceptual Metric; Peebles 2022, Scalable Diffusion Models with Transformers; Hoogeboom 2023, simple diffusion: End-to-end diffusion for high resolution images; van den Oord 2017, Neural Discrete Representation Learning; Esser 2020, Taming Transformers for High-Resolution Image Synthesis; Chang 2022, MaskGIT; Tian 2024, Visual Autoregressive Modeling; Li 2024, Autoregressive Image Generation without Vector Quantization.

### latent-diffusion-models — Latent diffusion
goal: move generation into a smaller space, and use a transformer there.
train: on the GPU, a small code for images and a small transformer on it; images that show what the code has lost; schedules compared at two sizes.
- image-autoencoders: train a code for images with pixel, feature (perceptual) and adversarial losses, and see what each one repairs · after: variational-autoencoders, generative-adversarial-networks, transfer-learning, u-net
- latent-diffusion: run diffusion on codes, with the right scaling, and find faults that come from the code and not from the generator · after: image-autoencoders, prediction-targets
- diffusion-transformers: replace the U-shaped denoiser by a transformer on patches, with time and label scaling its layers · after: latent-diffusion, conditional-denoising, position-encodings
- resolution-and-noise-schedule: choose which noise levels to train on most, and shift them toward more noise for larger images, since noise hides fine detail first · after: sampler-steps-and-quality, prediction-targets, signal-to-noise-ratio, sampling-theorem

### images-as-tokens — Images as tokens
goal: generate images the way language models write.
train: on the GPU with small images; time and quality against diffusion at equal size.
- vector-quantization: turn images into tokens from a learned list, pass the gradient through the choice, and keep the whole list in use · after: image-autoencoders
- autoregressive-image-generation: write an image as a row of tokens, or scale by scale, with a causal transformer · after: vector-quantization, autoregressive-models, small-transformer-training
- masked-token-generation: fill in many tokens at a time, the surest first · after: autoregressive-image-generation

## 4 — Text-to-image generation
kind: core
needs: generative/3, cv/4
goal: take apart a pretrained text-to-image model, bend it to one's own subjects and layouts within 16 GB, and judge whether it did what was asked.
read: Esser 2024, Scaling Rectified Flow Transformers for High-Resolution Image Synthesis; Ghosh 2023, GenEval; Meng 2021, SDEdit; Ruiz 2022, DreamBooth; Zhang 2023, Adding Conditional Control to Text-to-Image Diffusion Models.

### conditioning-on-text — Conditioning on text
goal: connect words to a generator, and measure whether they are obeyed.
train: on the GPU, a small generator with captions, and a pretrained one that is run and taken apart; a written map of what a model fails at.
- text-conditioning: feed the tokens of a caption to a generator, by cross-attention or by joint attention, and test which words it uses · after: diffusion-transformers, image-text-contrastive-learning
- text-to-image-evaluation: score obedience by a shared space, by checks for things and by human choice, and see where they disagree · after: text-conditioning, zero-shot-classification, frechet-inception-distance, paired-comparisons
- compositional-prompt-failures: test count, relation, negation and rare pairs one by one, and state where a model breaks · after: text-to-image-evaluation, open-vocabulary-detection

### editing-and-control — Editing and control
goal: change a given image, teach a new subject, and prescribe a layout.
train: one's own photos; on the GPU, parts of a pretrained model tuned on few images; judged by likeness, obedience and what else was damaged.
- editing-by-partial-noising: add some noise to an image and denoise it under another prompt, and choose how much · after: text-conditioning, classifier-free-guidance
- subject-personalization: teach a generator one's own subject from few photos without spoiling the rest or copying the photos · after: text-conditioning, catastrophic-forgetting, memorization-tests
- spatial-control: add a branch that obeys edges, depth or poses, and starts without doing any harm · after: text-conditioning, canny-edge-detection

## 5 — Generation in few steps
kind: niche
needs: generative/3, calculus/4, deep-learning/4
goal: train generators that need one or few steps, with and without a teacher, and compare them at honest cost.
read: Salimans 2022, Progressive Distillation for Fast Sampling of Diffusion Models; Song 2023, Consistency Models; Lu 2024, Simplifying, Stabilizing and Scaling Continuous-Time Consistency Models; Yin 2023, One-step Diffusion with Distribution Matching Distillation; Boffi 2024, Flow map matching with stochastic interpolants; Geng 2025, Mean Flows for One-step Generative Modeling; Deng 2026, Generative Modeling via Drifting; Ravishankar 2026, Setting-Matched and Semantics-Scaled Benchmarking of One-Step Generative Models Against Multistep Diffusion and Flow Models.

Open questions: stable training from scratch in one step; the same quality with text as with labels; whether the many methods are one method; scores that do not reward a trick of guidance.

### distilling-a-sampler — Distilling a sampler
goal: pack the many steps of a teacher into few.
train: in code on points in the plane, where the true paths are known; on the GPU, a small teacher and its student.
- progressive-distillation: train a student to do two steps of its teacher in one, again and again · after: sampler-steps-and-quality, knowledge-distillation, prediction-targets
- consistency-models: train a network to give the same end point from every place on a path · after: progressive-distillation, stop-gradient-losses
- distribution-matching-distillation: move the student's samples by the difference of two scores in place of matching paths · after: denoising-score-matching, forward-and-reverse-kl, knowledge-distillation

### learning-flow-maps — Flow maps
goal: learn where any point on a path will be at any later time.
train: the rule that ties a jump to its slope by hand; on the GPU, small images from scratch; a written critique of a table of one-step results.
- average-velocity-models: train a network for the mean speed over a stretch of time (MeanFlow), through the rule that ties it to the speed at a moment · after: marginal-velocity, jacobian-vector-products, stop-gradient-losses
- flow-map-composition: require that two jumps in a row equal one long jump, and compare the ways to enforce it · after: average-velocity-models, consistency-models
- drifting-models: move the output of a one-step generator during training, drawn by data and pushed off by its own samples · after: kernel-methods, distribution-matching-distillation, stop-gradient-losses
- few-step-evaluation: compare methods with steps, guidance, training cost and choice of metric held equal · after: flow-map-composition, guidance-trade-off, research-reports

## 6 — Representations for generation
kind: crossing
needs: generative/3, cv/4
goal: explain what makes a space easy to generate in, build generators on features made for seeing, and test whether seeing and drawing help each other.
read: Yu 2024, Representation Alignment for Generation; Zheng 2025, Diffusion Transformers with Representation Autoencoders; Li 2025, Back to Basics: Let Denoising Generative Models Denoise; Skorokhodov 2025, Improving the Diffusability of Autoencoders; Singh 2025, What matters for Representation Alignment; Tang 2023, Emergent Correspondence from Image Diffusion; Zhou 2024, Transfusion; Zhao 2025, Unified Multimodal Understanding and Generation Models.

Open questions: codes, features or bare pixels; one representation for seeing and drawing; whether drawing teaches a model to see.

### latent-space-design — Codes, features or pixels
goal: compare spaces by what they lose and by how hard they are to generate in.
train: on the GPU with small images and fixed budgets; spaces with a planted fault; one change at a time.
- latent-diffusability: change dimension, spectrum and smoothness of a code, and see rebuilding improve while generation gets worse · after: latent-diffusion, image-spectra
- representation-alignment: speed up a generator by pulling its inner features toward those of a pretrained encoder, and test which part of them helps · after: diffusion-transformers, linear-probing, self-distillation
- representation-autoencoders: run diffusion on the features of a pretrained encoder, with a decoder back to pixels, and adapt schedule and width · after: latent-diffusability, representation-alignment, resolution-and-noise-schedule
- pixel-space-diffusion: generate in bare pixels with large patches, and show why predicting the image works there and predicting the noise fails · after: diffusion-transformers

### unified-models — Unified multimodal models
goal: train one model for words and images, and test whether one task helps the other.
train: on the GPU, small models on synthetic scenes with captions; a plan for an ablation that can answer the question.
- generator-feature-probing: read classes, depth or matching points out of the inner activations of a generator, and compare with an encoder made for seeing · after: diffusion-transformers, linear-probing, patch-feature-analysis
- unified-multimodal-models: train one transformer that predicts words and denoises images · after: diffusion-transformers, visual-tokens
- generation-for-understanding: test with equal data and cost whether learning to generate improves understanding, and the other way round · after: unified-multimodal-models, generator-feature-probing, blind-baselines, research-questions

## 7 — Diffusion in continuous time
kind: deep
needs: generative/2
goal: read and use the theory papers of the field: solve and reverse a stochastic differential equation, compare two noisy processes, compute likelihoods, and see reward tuning as a problem of control.
read: Särkkä and Solin 2019, Applied Stochastic Differential Equations (free online), chapters 3 to 5 and 7; Anderson 1982, Reverse-time diffusion equation models; Song 2020, Score-Based Generative Modeling through Stochastic Differential Equations; Kingma 2021, Variational Diffusion Models; Kingma 2023, Understanding Diffusion Objectives as the ELBO with Simple Data Augmentation; Albergo 2023, Stochastic Interpolants; Bradley 2024, Classifier-Free Guidance is a Predictor-Corrector; Domingo-Enrich 2024, Adjoint Matching.

Open questions: what guidance samples from; which path and how much noise are best, and why; how theory explains the design choices that work; reward tuning that keeps the promised distribution.

### stochastic-differential-equations — Stochastic differential equations
goal: solve the one case that everything else is built from, and pass from the equation of one particle to that of the whole density.
train: derivations by hand, typed as formulas; simulations checked against known means, spreads and histograms.
- ornstein-uhlenbeck-process: solve the noisy pull toward zero in closed form, and find the forward process of diffusion in it · after: euler-maruyama, forward-noising-process
- ito-formula: differentiate a function of a noisy variable, with the extra second-order term · after: euler-maruyama
- fokker-planck-equation: write how the density of a noisy motion changes, as transport by the drift and spreading by the noise · after: ito-formula, continuity-equation
- girsanov-divergence: get the divergence between two noisy processes from the squared difference of their drifts · after: euler-maruyama, gaussian-kl-divergence

### score-based-sdes — Diffusion models as stochastic differential equations
goal: run the noising backward, and get a likelihood out of a diffusion model.
train: reversals by hand for a Gaussian; exact likelihoods in code on points in the plane, checked against a known density.
- reverse-time-sde: run the noising backward with a drift corrected by the score, and get the noiseless sampler as one special case · after: fokker-planck-equation, ornstein-uhlenbeck-process, denoising-score-matching
- log-density-along-a-flow: follow the log-density of a moving point by adding up the divergence on its way · after: continuity-equation, change-of-variables-for-densities, euler-method
- likelihood-by-probability-flow: compute how likely a trained diffusion model finds a given sample, by following its noiseless path back to the noise · after: deterministic-sampling, log-density-along-a-flow
- variational-diffusion-bound: read the denoising loss as a bound on the likelihood, with one weight for every noise level · after: evidence-lower-bound, girsanov-divergence, prediction-targets

### guided-and-controlled-diffusion — Guided and controlled diffusion
goal: say which distribution a guided or tuned sampler really draws from, and choose the change that gives the wanted one.
train: Gaussian mixtures by hand; in code, problems in the plane where the target is known and can be checked.
- stochastic-interpolants: describe diffusion and flow models as one choice of path between noise and data and one choice of noise along it · after: diffusion-flow-equivalence, reverse-time-sde
- distribution-of-guided-samples: work out what guided sampling really draws from, and why it is not the sharpened distribution it seems to promise · after: classifier-free-guidance, reverse-time-sde
- stochastic-optimal-control: add a control to the drift at a quadratic price, and read the tuning of a sampler toward a reward as this problem · after: girsanov-divergence, reverse-time-sde

## 8 — Memorization and generalization of generators
kind: deep
needs: generative/3, ml/3, deep-learning/4
goal: explain by experiment and small theory why a generator does not simply repeat its data, how its errors reach the samples, and whether the scores of the field can be believed.
read: Gu 2023, On Memorization in Diffusion Models; Somepalli 2022, Diffusion Art or Digital Forgery?; Kadkhodaie 2023, Generalization in diffusion models arises from geometry-adaptive harmonic representations; Kamb 2024, An analytic theory of creativity in convolutional diffusion models; Bonnaire 2025, Why Diffusion Models Don't Memorize; Falck 2025, A Fourier Space Perspective on Diffusion Models; Dieleman 2024, Diffusion is spectral autoregression (blog); Stein 2023, Exposing flaws of generative model evaluation metrics and their unfair treatment of diffusion models.

Open questions: what makes real, large models create; how to know before release that nothing was copied; what to measure in place of the Fréchet distance.

### from-copying-to-creating — From copying to creating
goal: find the border between repeating and creating, and what moves it.
train: on the GPU, many small models over size of data and network; exact denoisers in code; a prediction before each run.
- empirical-optimal-denoiser: write the best possible denoiser for a finite set of images, and see that it can only repeat them · after: denoising-score-matching, kernel-methods
- memorization-threshold: find how many images a model of given size needs before two models trained on separate data make the same new images · after: empirical-optimal-denoiser, memorization-tests, double-descent, paper-reproduction
- late-memorization: show that copying sets in late in training, and predict when · after: memorization-threshold
- local-denoiser-theory: predict new images from an exact denoiser that sees only small patches, and compare with a trained network · after: empirical-optimal-denoiser, receptive-field

### from-loss-to-samples — From the loss to the samples
goal: say how what a denoiser gets wrong, and what order it works in, shows in the samples.
train: Gaussians and their mixtures by hand; in code, errors planted at one noise level and measured in the samples; rankings of models under several metrics, with a written critique.
- spectral-autoregression: show that sampling fixes slow waves first, and test whether this order is needed · after: resolution-and-noise-schedule
- denoiser-error-propagation: predict how an error of the denoiser at one noise level shows in the samples · after: sampler-steps-and-quality, prediction-targets
- intrinsic-dimension: estimate from a denoiser how many directions the data really have around an image · after: denoising-score-matching, principal-component-analysis
- metric-failures: show cases where the Fréchet distance ranks models against human judgment, and what another feature extractor changes · after: likelihood-versus-sample-quality, frechet-inception-distance, transfer-learning
