# Bits & Bobs (`bits-and-bobs`)

A drawer of good things that lie on no way. Nothing on the ten maps builds on what is here, so nothing is missed by leaving a group shut; each group is worth some days when one feels like it. There are three kinds. The first five groups are vision without learning and the craft of fast array code: quick to check, close to one's own photos, and good for a day when training a network is too much. The next four are models and methods that every introduction to AI names and no destination asks for: papers and people in the field take them for known. The last two take a model that is already trained: one looks at a classifier from three sides that its accuracy does not show, the other leads a photo back to the noise that a diffusion model would have made it from.

The order means nothing. A skill may build on the maps; the prerequisites say where.

### numpy-craft — NumPy craft
goal: write array code without Python loops, that is fast and right to the last bit.
train: short functions in code against a time limit that loops break; hidden tests with awkward types and shapes.
- broadcasting: do pairwise and batched operations by stretching axes of length one
- sliding-window-views: compute over all windows of an array at once, by views or by a sum of shifted slices · after: broadcasting
- fancy-indexing: gather many values at once with index arrays, also as a table applied to every pixel
- grouped-reductions: count and add up by group with bincount and the unbuffered ufuncs · after: fancy-indexing
- vectorized-conditionals: work out cases for each element with masks, where and select
- integer-and-float-dtypes: keep integers from overflowing, round exactly, and return the type that came in

### fast-window-filters — Fast and masked window filters
goal: get sums, means and spreads of any window at a cost that does not grow with it, also where data are missing.
train: code with a limit on time; a few windows by hand; a photo with holes, or a raw mosaic from a sensor, to fill in.
- integral-images: answer any sum over a rectangle in four look-ups, from a table built once · after: boundary-handling
- local-statistics: compute means, variances and covariances of all windows with fast sums · after: integral-images, covariance-and-correlation
- normalized-convolution: filter data with holes or borders by dividing by the filtered mask · after: gaussian-blur
- demosaicing: rebuild a color image from a sensor that measured one color at each pixel · after: normalized-convolution, interpolation

### thresholds-and-regions — Thresholds, morphology and regions
goal: turn a photo into a clean mask, and the mask into a list of objects, without any learning.
train: small masks by hand; code against a time limit on large ones; objects counted in one's own photos under uneven light.
- color-thresholding: cut out things by rules on hue, saturation and brightness · after: color-spaces
- otsu-threshold: choose the gray value that separates two groups best, from the histogram alone · after: histograms-and-tone-curves, variance
- morphological-operations: grow and shrink a mask, and remove specks or holes by doing both
- connected-components: give each blob of a mask its own number, by flooding or by union–find
- region-properties: get area, box and mean of all blobs in one pass · after: connected-components, grouped-reductions
- distance-transform: compute for each pixel of a mask the exact distance to the background
- classical-segmentation-pipelines: chain smoothing, threshold and cleaning into a mask that survives noise and shadows, and drop outliers by size, shape or a median · after: otsu-threshold, morphological-operations, region-properties, median-and-bilateral-filters

### shape-and-layout — Shape and layout
goal: describe a shape by a few numbers, and find lines, corners and rows in a picture of them.
train: small shapes by hand; in code, shapes to sort, rows of text to count, a sheet of paper to find in one's own photo.
- image-moments: get center, spread and main direction of a blob from sums over its pixels · after: covariance-matrix
- shape-descriptors: build numbers that ignore place, size and rotation, and sort shapes with them · after: image-moments
- convex-hull: find the corners of the tightest convex outline of a set of points · after: cross-product
- hough-transform: find lines and circles by letting each edge pixel vote for all that pass through it · after: canny-edge-detection, vector-projection
- projection-profiles: add up rows or columns, and read lines of text or a layout from the sums
- quadrilateral-corners: find the four corners of a sheet or a card, and put them in order · after: hough-transform, convex-hull

### image-quality-and-registration — Image quality and registration
goal: put a number on how sharp, how close or how small an image is, and find the shift between two images from their spectra.
train: windows and blocks by hand; metrics in code against a reference; a pair of shifted, noisy photos.
- structural-similarity: compare two images by brightness, contrast and pattern in small windows (SSIM), and find where this disagrees with squared error · after: covariance-and-correlation, gaussian-blur
- focus-measures: give an image one number for its sharpness, and pick the sharpest of a series · after: smoothing-and-derivative-filters, variance
- phase-correlation: find the shift between two images from the phases of their spectra · after: convolution-theorem, image-spectra
- transform-coding: turn blocks of an image into waves, round them as JPEG does, and trade size against error · after: image-spectra, entropy

### classical-classifiers — Trees, margins and simple Bayes
goal: know the models that still win on tables, and say when to prefer them to a network.
train: one split, one margin and one table of counts by hand; from scratch in code on small tables of data, against a linear model; a written choice of model for a given problem.
- decision-trees: split data by the question that leaves the least disorder, and see a deep tree learn by heart · after: entropy, overfitting
- random-forests: average many trees grown on resampled data, and explain why the average is steadier than its parts · after: decision-trees, bootstrap
- gradient-boosting: add small trees one after another, each fitted to what the others leave over · after: decision-trees, gradient-descent
- naive-bayes: classify by counting, as if all features were independent, and see when this lie does no harm · after: bayes-rule, maximum-likelihood
- support-vector-machines: find the border with the widest margin, read which points hold it, and bend it with a kernel · after: logistic-regression, lagrange-multipliers, kernel-methods

### exact-probability-models — Gaussian processes and normalizing flows
goal: get an exact probability out of a model, for a prediction or for a whole sample, and say what this exactness costs.
train: a curve through two points and one invertible layer by hand; in code, a curve with its band of doubt from a few noisy points, and a cloud in the plane judged by likelihood on held-out data.
- gaussian-processes: predict a curve from few points by conditioning one large Gaussian, with a kernel for likeness, and see the doubt grow away from the data · after: gaussian-conditioning, kernel-methods
- normalizing-flows: build an invertible network whose likelihood comes from the change of variables · after: change-of-variables-for-densities, maximum-likelihood, training-loop

### sequence-and-graph-models — Sequence and graph models beside the transformer
goal: follow a hidden state through time, exactly where this is possible and with a learned memory where not, pass messages along the edges of a graph, and say what attention changed.
train: two or three steps by hand; in code, a noisy track to smooth, a text to continue and the nodes of a small graph to label; gradients measured over many steps.
- hidden-markov-models: find the likeliest hidden path behind what was seen, by dynamic programming (Viterbi) · after: markov-chains, bayes-rule
- kalman-filter: follow a moving point by predicting and correcting with Gaussians · after: gaussian-conditioning, maps-and-sums-of-gaussians
- word-embeddings: learn vectors for words from the company they keep (word2vec), and read likeness and analogies off them · after: logistic-regression
- recurrent-neural-networks: carry a state from step to step, send gradients back through time, and see them vanish · after: vanishing-gradients, token-embeddings
- long-short-term-memory: keep a memory behind gates, and show that it reaches further back than a plain recurrence · after: recurrent-neural-networks
- beam-search: keep the few likeliest beginnings while writing a sequence, and see why the likeliest text is often dull · after: temperature-and-nucleus-sampling
- graph-neural-networks: let each node of a graph gather from its neighbors with shared weights (message passing), see that the numbering of the nodes does not matter, and find attention to be the case where all nodes are linked · after: dot-product-attention, training-loop

### search-and-planning — Search, games and exploration
goal: find a path, a move or an arm by looking ahead, when the rules are known or can be tried.
train: small graphs and game trees by hand; in code, puzzles against a limit on visited states, and players that must win.
- a-star-search: find the shortest path with a guess that never promises too much, and count what the guess saves
- minimax-search: choose a move against an opponent who plays best, and skip branches that cannot matter (alpha–beta)
- monte-carlo-tree-search: grow a game tree where trying still pays, and judge its leaves by playing on · after: minimax-search, upper-confidence-bounds
- thompson-sampling: choose an arm by drawing one world from what is believed so far · after: exploration-and-regret, maximum-a-posteriori

### inspecting-classifiers — Fooling and explaining a classifier
goal: look at a trained classifier from three sides that its accuracy does not show.
train: on the GPU or the CPU with a small trained network; one step of the gradient by hand; a written answer on what such a map does and does not prove.
- adversarial-examples: flip the answer by a change too small to see, one step along the gradient of the input · after: convolutional-classifiers
- saliency-maps: show which pixels a decision leans on, by gradients or by class activation, and show how such a map can mislead · after: convolutional-classifiers
- t-sne-and-umap: draw the features of many examples as a map in the plane that keeps neighbors together, and say which distances and cluster sizes in it mean nothing · after: hidden-representations, principal-component-analysis, nearest-neighbors, cross-entropy-and-kl-divergence

### inverting-a-generator — From an image back to its noise
goal: edit a real photo with a diffusion model and keep what should not change, by first finding the noise that the photo comes from.
train: a few steps back and forth by hand on points; in code, a photo led to noise and rebuilt, with the error drawn against the number of steps and the strength of guidance.
- diffusion-inversion: find the noise that leads back to a given image, and see what guidance breaks · after: editing-by-partial-noising, deterministic-sampling
