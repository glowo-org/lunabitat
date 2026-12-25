# Signals and systems (`signals`)

DRAFT for the owner's review (W-026, job 4).

What CV needs of signals (D-016): why a filter does what it does, what a blur keeps, what halving an image without a blur invents, and how to find a known shape in noise. Signals here are samples in an array, in one dimension first and then as images. Left out on purpose: the Laplace and z transforms, continuous-time circuits and control, which CV does not use. `fft`, `convolution-theorem` and `frequency-filtering` came from the CV topics with their ids, so the CV problems that train them count here too.

Reading for the whole subject: Smith, *The Scientist and Engineer's Guide to Digital Signal Processing* (free, https://www.dspguide.com/); Downey, *Think DSP* (free, https://greenteapress.com/wp/think-dsp/); Oppenheim, MIT RES.6-007 *Signals and Systems* (https://ocw.mit.edu/courses/res-6-007-signals-and-systems-spring-2011/).

## waves — Sinusoids and sampling

goal: describe a wave by its amplitude, frequency and phase, and say what is left of it once it is only a row of samples.
read: *Think DSP* chapters 1, 2 and 11; the DSP guide, chapter 3.

- sinusoid: amplitude, frequency and phase of a wave; the sum of two waves of one frequency
- complex-exponential: a complex number as an arrow that turns; Euler's formula, and a wave as the shadow of the arrow · after: sinusoid, transforms-2d
- sampling: samples per second and per period, and the highest frequency that survives (Nyquist) · after: sinusoid
- aliasing: the lower frequency that an undersampled wave passes for; why one blurs before dropping samples · after: sampling

## systems — Linear time-invariant systems

goal: say what a filter does to any signal once it is known what it does to a single impulse.
read: 3Blue1Brown, "But what is a convolution?"; the DSP guide, chapters 5 to 7 and 19; *Think DSP* chapter 10.

- linear-system: linearity and shift invariance, and how to test a system for both · after: linear-combination
- convolution: the convolution sum: flip, shift, multiply, add; the length of the result, and the difference from correlation · after: linear-system, dot-product
- impulse-response: the answer to one impulse describes the whole system; two filters in a row as one · after: convolution
- recursive-filter: a filter that uses its own output, such as exponential smoothing; when it settles and when it blows up · after: impulse-response

## fourier — The Fourier transform

goal: write a signal or an image as a sum of waves, and read from the spectrum what the signal is made of.
read: 3Blue1Brown, "But what is the Fourier Transform?"; *Think DSP* chapters 7 and 8; the DSP guide, chapters 8 to 12.

- fft: the discrete Fourier transform, its frequencies and wrap-around · after: complex-exponential, orthogonal-matrix
- spectrum: magnitude and phase; what a shift of the signal changes, and the symmetry of a real signal · after: fft
- convolution-theorem: correlation and convolution as products of spectra · after: fft, convolution
- image-spectrum: the transform in two dimensions: every coefficient is a pattern of stripes with a direction and a width · after: spectrum

## filters — Filters seen in frequency

goal: choose or design a filter by the frequencies it lets through, and know what it costs in space.
read: the DSP guide, chapters 14 to 16; *Think DSP* chapters 3 and 8.

- frequency-response: how much of each wave a filter keeps; why a Gaussian blur is gentle and a box blur is not · after: impulse-response, fft
- frequency-filtering: low-, high- and band-pass filters designed in the frequency domain · after: frequency-response, convolution-theorem
- windowing: what cutting a signal off does to its spectrum, and how a window softens it · after: spectrum
- rate-change: changing the sampling rate: blur and drop, or fill in and smooth; interpolation as a filter · after: aliasing, frequency-response

## noise — Noise and restoration

goal: find a known shape in a noisy signal, and undo a blur without blowing up the noise.
read: *Think DSP* chapters 4 and 5; the DSP guide, chapters 2, 7 and 17; Szeliski, *Computer Vision: Algorithms and Applications* (free, https://szeliski.org/Book/), section 3.4.

- noise-model: white noise, the signal-to-noise ratio, and what averaging does to it · after: variance-rules, gaussian-distribution
- autocorrelation: a signal compared with itself shifted; what it says about noise and about repeats · after: convolution, noise-model
- matched-filter: why correlating with the shape itself is the best detector in white noise · after: autocorrelation
- deconvolution: undoing a blur by dividing spectra, why that blows up the noise, and the Wiener filter · after: convolution-theorem, noise-model, regularized-least-squares
