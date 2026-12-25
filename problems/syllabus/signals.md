# Signals and systems (`signals`)

kind: foundation
serves: `cv` (filters, resizing, pyramids: an image is a sampled signal), `deep-learning` (the convolution layer, strides, position encodings), `generative` (what noise hides first in an image, and what a larger image adds).
aim: treat a sequence or an image as a signal: filter it by convolution, sample and resample it without false detail, and read and shape its content as a sum of waves.

Two short core stages. Stage 1 gives convolution and sampling without any Fourier transform, so that the first stage of `cv` and the convolution layer come early. Stage 2 is the frequency view, and waits until diffusion models call for it. This subject owns filtering, sampling, frequency and noise, whatever the content; `cv` begins where the content of a picture matters. Two branches stand where the subject meets networks and generators.

Left out on purpose: the Laplace and z-transforms, recursive and analog filter design, control, modulation, audio, wavelets. Named image filters, resizing and pyramids are in `cv`.

## 1 — Convolution and sampling
kind: core
needs: linalg/1
goal: filter a sequence or an image by convolution, by hand and in code, and shrink or enlarge it without inventing detail.
read: Smith, The Scientist and Engineer's Guide to Digital Signal Processing (free online), chapters 3, 5, 6, 7 and 24; Torralba, Isola and Freeman, Foundations of Computer Vision (free online), chapters 15, 20 and 21.

### linear-filters — Linear filters
goal: describe a filter by one short sequence, and compute what it does to any input.
train: short sequences by hand, typed as vectors; a convolution written without library calls; a hidden pattern to find in a noisy recording.
- cross-correlation: slide a pattern along a signal, and find where it fits best · after: dot-product
- convolution: convolve two short sequences with the right length, tell this from correlation, and reorder or merge the filters of a chain · after: cross-correlation
- impulse-response: test whether a system is linear and shift-invariant, and know it then from its answer to a single impulse · after: convolution
- smoothing-and-derivative-filters: design small filters that average, or that take first and second differences, and say what each keeps of a signal · after: convolution

### image-convolution — Convolution in two dimensions
goal: filter an image with a small kernel, and predict the size and the border of the result.
train: small grids by hand, typed as matrices; code checked on images, against a time limit; counting operations.
- convolution-2d: slide a small kernel over an image, flipped or not, and predict the size of the output · after: convolution
- separable-filters: split a kernel into a row pass and a column pass where this is possible, and count the saving · after: convolution-2d, matrix-multiplication
- boundary-handling: choose between zero, repeated and mirrored borders, and see what each does near the edge · after: convolution-2d

### sampling-and-interpolation — Sampling and interpolation
goal: change the sampling rate of a signal without damage that could have been avoided.
train: a false wave named by hand; signals shrunk and enlarged in code, judged by the error that remains; aliasing to spot in a figure.
- sinusoids: write a wave with its amplitude, frequency and phase, and add two of the same frequency
- aliasing: predict which slow wave a fast one turns into when it is sampled too rarely · after: sinusoids
- anti-aliased-downsampling: smooth before dropping samples, and choose how much · after: aliasing, smoothing-and-derivative-filters
- interpolation: fill in between samples by the nearest, linear and cubic rules, each a filter with its own blur · after: convolution-2d

## 2 — The frequency domain
kind: core
needs: signals/1, probability/2
goal: split a signal or an image into waves, read what its spectrum says, and say which of its details a filter, a sampling rate or noise leaves intact.
read: Smith, The Scientist and Engineer's Guide to Digital Signal Processing, chapters 8 to 10; Torralba, Isola and Freeman, Foundations of Computer Vision, chapter 16; Downey, Think DSP (free online).

### fourier-transform — The discrete Fourier transform
goal: move a signal or an image into the frequency domain, and read it there.
train: transforms of four samples by hand; photos to match with their spectra; the spectrum of one's own photos measured in code.
- complex-exponentials: write a wave as a turning arrow, and add and multiply waves by adding and turning arrows · after: sinusoids, plane-transformations
- discrete-fourier-transform: get the strength and shift of each wave in a signal by dot products with turning arrows, as a change of basis, and fast by the FFT · after: complex-exponentials, orthogonal-matrices, change-of-basis
- power-spectrum: read which waves a signal holds, turn bin numbers into cycles, and tell a real line from the smear of a cut-off window · after: discrete-fourier-transform
- image-spectra: read edges, textures and scales from the spectrum of an image, and measure that photos hold most of their power in slow waves · after: power-spectrum, convolution-2d

### filtering-in-frequency — Filters, sampling and noise in frequency
goal: say what a filter, a sampling rate or noise does to each frequency.
train: the response of small filters by hand; a stripe pattern removed in code; the frequency named at which noise drowns a photo, and checked by measuring.
- convolution-theorem: filter by multiplying spectra, and read from the spectrum of a filter what it lets through · after: discrete-fourier-transform, convolution
- sampling-theorem: say which frequencies a sampling rate can hold, by seeing sampling as copies of the spectrum that must not overlap · after: power-spectrum, aliasing, convolution-theorem
- signal-to-noise-ratio: measure signal against noise, for a whole image and for each frequency, and say which details noise drowns first · after: image-spectra, covariance-and-correlation

## 3 — Inverse problems
kind: crossing
needs: signals/2, generative/2
goal: recover an image from blurred, missing or few measurements, with a prior made by hand or learned by a generator, and say which details were measured and which were made up.
read: Beck 2009, A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems; Venkatakrishnan 2013, Plug-and-Play Priors for Model Based Reconstruction; Daras 2024, A Survey on Diffusion Models for Inverse Problems; Kawar 2022, Denoising Diffusion Restoration Models; Chung 2022, Diffusion Posterior Sampling for General Noisy Inverse Problems; Zhang 2024, Improving Diffusion Inverse Problem Solving with Decoupled Noise Annealing; Blau 2017, The Perception-Distortion Tradeoff; Zheng 2025, InverseBench.

Open questions: true samples from the posterior in place of merely nice pictures; operators that are unknown or not linear; error bars one can trust in medicine and science.

### regularized-inversion — Regularized inversion
goal: write a measurement as an operator, see what it lost for good, and undo the rest without blowing up the noise.
train: by hand on tiny operators; one's own photos deblurred, filled in and enlarged in code, judged by the error against the original.
- forward-operators: write blur, holes, shrinking and projections as an operator with its transpose, and test the pair · after: convolution-2d, sampling-theorem
- ill-posed-problems: say which parts of an image a measurement cannot see, or can see only in noise, and why plain inversion fails · after: forward-operators, condition-number, pseudoinverse
- wiener-filter: build the best linear denoiser from the spectra of image and noise, and undo a blur with it · after: ill-posed-problems, signal-to-noise-ratio, gaussian-conditioning
- sparse-recovery: recover an image from few measurements because it has few edges or few parts, by shrinking after each step · after: ill-posed-problems, l1-and-l2-regularization, regularized-least-squares
- plug-and-play-priors: put any denoiser in the place of the prior inside an iterative solver · after: sparse-recovery, wiener-filter, denoiser-as-conditional-mean

### diffusion-priors — Diffusion models as priors
goal: sample images that agree with the measurement, and separate evidence from invention.
train: on the GPU with a small pretrained diffusion model and one's own photos, blurred, masked or shrunk; a written verdict on which details can be trusted.
- diffusion-posterior-sampling: bend each denoising step toward the measurement · after: forward-operators, classifier-free-guidance
- null-space-projection: keep the measured part fixed, and let the generator fill only what was lost · after: ill-posed-problems, deterministic-sampling
- perception-distortion-trade-off: show that the closest and the most natural-looking restoration differ, and place methods between them · after: denoiser-as-conditional-mean, frechet-inception-distance, signal-to-noise-ratio
- hallucinated-detail-tests: use many samples to mark the details that the prior made up, and check whether the spread is honest · after: diffusion-posterior-sampling, probability-calibration

## 4 — Frequency and aliasing in networks
kind: crossing
needs: signals/2, deep-learning/4
goal: predict which frequencies a network learns, passes on or falsifies, and design networks that hold at every resolution.
read: Rahaman 2018, On the Spectral Bias of Neural Networks; Tancik 2020, Fourier Features Let Networks Learn High Frequency Functions in Low Dimensional Domains; Sitzmann 2020, Implicit Neural Representations with Periodic Activation Functions; Zhang 2019, Making Convolutional Networks Shift-Invariant Again; Karras 2021, Alias-Free Generative Adversarial Networks; Essakine 2024, Where Do We Stand with Implicit Neural Representations?

Open questions: one network for all resolutions; signals stored as networks that other networks can read; how far smoothness explains what networks learn.

### implicit-neural-representations — Implicit neural representations
goal: store a signal in the weights of a network, and control its detail.
train: on the GPU, one photo or shape fitted within a budget of weights; a drawing of which waves are learned when.
- spectral-bias: show that a network learns slow waves first, and measure how much later the fast ones come · after: power-spectrum, loss-curve-diagnosis
- fourier-features: feed coordinates to a network as waves, and choose their range between blur and noise · after: spectral-bias, position-encodings
- neural-fields: store an image or a shape in a small network, and draw quality against the number of weights · after: fourier-features, signal-to-noise-ratio

### aliasing-in-networks — Aliasing in networks
goal: find where a network breaks the rules of sampling, and repair it.
train: an image shifted by one pixel, and the answers that change counted; in code, layers that must pass a shift test; an ablation at equal cost.
- shift-sensitivity: measure how a network's answers change under tiny shifts, and trace this to its strides · after: pooling-and-strides
- anti-aliased-layers: put smoothing before strides and around non-linear layers, and weigh the gain against the cost · after: shift-sensitivity, ablation-studies
- resolution-generalization: run a network at another resolution than it was trained on, find what breaks, and mend its positions · after: position-encodings, interpolation
