# Computer vision (`cv`)

kind: destination
aim: handle an image as a signal and as a view of a world in three dimensions; build and judge systems that recognize, locate, segment and describe what a camera sees; and read current vision papers with a feeling for what is new in them.

Two roads run side by side from stage 1. One asks what is in the picture (stage 2), the other where things are (stage 3); neither waits for the other. Stage 4 takes the first road on to representations that are learned without labels and with words, on which most tasks now stand, up to a language model that can be asked about a picture. The learner's own photos are data from the first block on.

Three branches: scenes in three dimensions, the training of representations itself, and what vision–language models fail to see. Reinforcement learning helps with the last.

Left out on purpose: videos and tracking over time (only the motion between two frames stays), faces and body pose beyond keypoints, reading of text, medical and satellite images, robots. Classical image analysis without learning (thresholds, morphology, shape, Hough) is in Bits & Bobs. Making images belongs to `generative`.

## 1 — Images as signals
kind: core
needs: linalg/1, calculus/1, signals/1
goal: know what the numbers in a photo mean, and write by hand what a photo editor does: adjust, filter, find edges, resize, warp.
read: Szeliski, Computer Vision: Algorithms and Applications (2nd edition, free online), chapter 3; Torralba, Isola and Freeman, Foundations of Computer Vision (free online), chapters 15, 17, 18 and 20 to 23.

### pixels-and-color — Pixels and color
goal: get from stored numbers back to light, and change how an image looks point by point.
train: a few pixels by hand; functions in code, checked pixel by pixel on small grids and on one's own photos.
- gamma-and-linear-light: undo the curve with which cameras store light, and see why averaging without this goes wrong · after: exponentials-and-sigmoid
- color-spaces: go from RGB to gray and to hue, saturation and value, and choose the axes in which a thing is easy to separate · after: matrix-vector-product
- histograms-and-tone-curves: count pixel values, and change contrast by a stretch, a curve or an equalized histogram

### image-filtering — Filtering and edges
goal: smooth an image, find its edges, and find a patch in it.
train: filters written from scratch and checked against a reference, with limits on time; small grids by hand; one's own noisy photos.
- gaussian-blur: blur with a Gaussian of a chosen width, in two passes along rows and columns · after: separable-filters, boundary-handling
- image-gradients: get the strength and the direction of change at each pixel from derivative filters · after: gaussian-blur, smoothing-and-derivative-filters, gradient
- canny-edge-detection: turn gradients into thin, connected edges by keeping only the ridges and by two thresholds · after: image-gradients
- median-and-bilateral-filters: remove noise and keep edges, with filters that are not linear · after: gaussian-blur
- template-matching: find a patch in an image by squared differences and by normalized cross-correlation, and say what a change of light does to each · after: convolution-2d

### resizing-and-warping — Resizing, pyramids and warps
goal: change the size of an image without false detail, hold it at several scales at once, and bend it by a matrix.
train: resizing and warping in code, compared with a reference; transforms by hand, typed as matrices; two photos blended scale by scale.
- image-resizing: shrink and enlarge an image with the right filter for the factor, and with pixel centers in the right place · after: anti-aliased-downsampling, interpolation
- image-pyramids: split an image into layers from coarse to fine, change one, rebuild it, and blend two images with them · after: image-resizing, gaussian-blur
- homogeneous-coordinates: add one coordinate, so that shifts become matrices too, chain and undo whole motions, and get lines and their meeting points from cross products · after: plane-transformations, matrix-inverse, cross-product
- image-warping: bend an image by a given map, walking from the output back to the input so that no holes appear · after: homogeneous-coordinates, interpolation

## 2 — Recognition: classes, boxes and masks
kind: core
needs: cv/1, ml/2, deep-learning/3
goal: train and judge networks that classify, detect and segment, from scratch and from pretrained weights, and find out what they really look at.
read: He 2015, Deep Residual Learning for Image Recognition; Dosovitskiy 2020, An Image is Worth 16x16 Words; Geirhos 2020, Shortcut Learning in Deep Neural Networks; Lin 2017, Focal Loss for Dense Object Detection; Carion 2020, End-to-End Object Detection with Transformers; Ronneberger 2015, U-Net; Cheng 2021, Masked-attention Mask Transformer; Kirillov 2023, Segment Anything.

### image-classification — Image classification
goal: get a good classifier within a small budget, and find out where it cheats.
train: on the GPU, an accuracy to reach within a fixed time; one's own photos as a test set; a written diagnosis of a classifier that relies on the wrong thing.
- data-augmentation: change training images so that the label stays true, and measure what each change is worth · after: image-warping, overfitting, training-loop
- convolutional-classifiers: build and train a convolutional network, with residual paths when it is deep, to a given accuracy within a time limit · after: residual-connections, batch-normalization, pooling-and-strides, learning-rate-schedules, data-augmentation
- vision-transformers: cut an image into patches as tokens for a transformer, and compare its hunger for data with that of convolution · after: transformer-block, position-encodings, convolutional-classifiers
- shortcut-learning: show with a test set built for it that a classifier relies on background or texture, and how far it falls on new images · after: distribution-shift, convolutional-classifiers

### object-detection — Object detection
goal: find all objects with their boxes, and compute the score by which detectors are compared.
train: by hand on five boxes; in code, the full metric against a reference; on the GPU, a small detector on simple scenes.
- intersection-over-union: compare two boxes, or two regions, by the share they have in common
- non-maximum-suppression: remove the doubles of one object from a list of scored boxes · after: intersection-over-union
- average-precision: compute the detection score from boxes and confidences, and find what it hides · after: intersection-over-union, precision-recall-curves
- dense-object-detection: predict at each place of a feature map whether an object is there and where its sides are, with a loss that survives far more empty places than objects · after: non-maximum-suppression, convolutional-classifiers
- detection-transformers: match a fixed set of predictions one to one with the objects (Hungarian matching), so that no doubles need to be removed · after: average-precision, vision-transformers, network-conditioning

### segmentation — Segmentation and keypoints
goal: predict a label or a location for each pixel, and judge it by the right overlap.
train: small masks by hand; on the GPU, a small network on simple pictures or one's own; a released promptable model run on one's own photos.
- semantic-segmentation: train a network that labels every pixel, with a loss that small and thin regions survive · after: u-net, training-loop
- segmentation-metrics: score regions by overlap for each class and by object, and choose the score that fits the task · after: intersection-over-union, confusion-matrix
- keypoint-heatmaps: locate points such as corners or joints by predicting one map of likelihood for each · after: u-net, training-loop
- mask-classification: let each of a set of queries produce one mask with one class, and solve classes, objects and both at once in the same way · after: detection-transformers, semantic-segmentation
- promptable-segmentation: get a mask from a click or a box with a released model, and tune a part of it on new images · after: mask-classification, transfer-learning

## 3 — Cameras and geometry
kind: core
needs: cv/1, calculus/2, probability/1
goal: match photos, stitch them, calibrate one's own camera, and go from pixels to cameras and points in space and back.
read: Szeliski, Computer Vision: Algorithms and Applications, chapters 2, 7 to 9, 11 and 12; Hartley and Zisserman, Multiple View Geometry in Computer Vision, the parts on camera models, two-view geometry and N-view methods; Foundations of Computer Vision, chapters 38 to 41, 44 and 46 to 48.

### features-and-matching — Features, matches and homographies
goal: find the same points in two photos and the map between them, though a third of the matches are wrong.
train: small patches and one line of the system by hand; detectors and matchers in code from scratch; a panorama of one's own photos, judged by its error in pixels.
- corner-detection: tell flat, edge and corner apart by how a patch changes under small shifts · after: image-gradients, quadratic-forms
- local-descriptors: describe the patch around a point by its gradient directions, so that light and small shifts do little · after: corner-detection, image-pyramids
- descriptor-matching: find the closest descriptions among many without loops, and reject the doubtful by the second-best match · after: local-descriptors
- homography-estimation: find the map between two views of a plane from matched points, with the points normalized first · after: homogeneous-coordinates, homogeneous-least-squares, condition-number
- ransac: fit in spite of many wrong matches by trying small samples, and compute how many tries are needed · after: descriptor-matching, homography-estimation, independence
- image-stitching: straighten a photographed plane, and join overlapping photos without a visible seam · after: ransac, image-warping

### camera-models — Camera models
goal: say where a point in space lands in a photo, and which points could have landed there.
train: projections by hand with easy numbers; poses chained and inverted in code; one's own phone, calibrated with a printed board.
- pinhole-camera: project points of space to pixels, also through a lens that bends the image, and turn a pixel back into a ray · after: homogeneous-coordinates
- camera-pose: go between world, camera and pixel axes without mixing up the direction · after: pinhole-camera, orthogonal-matrices, change-of-basis
- rotation-representations: go between a rotation matrix, an axis with an angle, and a quaternion, and blend two rotations · after: camera-pose, eigenvalues-and-eigenvectors
- camera-calibration: find the focal length, the center and the lens distortion of one's own camera from photos of a flat pattern · after: camera-pose, homography-estimation, gauss-newton-method

### two-view-geometry — Two views
goal: use what two images of one scene must obey, to get depth or motion out of them.
train: by hand on a pair with a sideways shift; in code from matches with errors; judged by angle, distance and flow error.
- epipolar-geometry: find the line on which a match must lie, and estimate the matrix behind it (fundamental or essential) from matches · after: camera-pose, ransac
- triangulation: find a point from two rays that do not quite meet, and say when its depth cannot be trusted · after: camera-pose, homogeneous-least-squares, condition-number
- relative-pose: take the turn and the direction of motion out of this matrix, and pick the one solution that lies in front of both cameras · after: epipolar-geometry, triangulation
- stereo-disparity: get dense depth from two aligned views by comparing patches along rows · after: triangulation, template-matching
- optical-flow: estimate the motion of small patches between two frames, from coarse to fine, and say where it cannot be known · after: corner-detection, least-squares, image-pyramids

### multi-view-reconstruction — Many views
goal: join many views to one consistent scene, and compare it with the truth.
train: in code on small real sets of photos; judged by the error in pixels and against true positions after alignment.
- perspective-n-point: find the camera from points whose places in space are known · after: camera-calibration, ransac
- bundle-adjustment: refine all cameras and points together by the error in pixels, using that most of them never meet · after: perspective-n-point, relative-pose, rotation-representations
- similarity-alignment: lay one set of points on another by the best rotation, shift and scale (Procrustes), and so score a scene whose scale no photo can tell · after: svd, rotation-representations, least-squares

## 4 — Visual representations, with and without words
kind: core
needs: cv/2, language-models/2
goal: train and probe visual representations without labels, put light heads on them, link them with words, and connect them to a language model.
read: Chen 2020, A Simple Framework for Contrastive Learning of Visual Representations; Caron 2021, Emerging Properties in Self-Supervised Vision Transformers; He 2021, Masked Autoencoders Are Scalable Vision Learners; Siméoni 2025, DINOv3; Ranftl 2019, Towards Robust Monocular Depth Estimation; Radford 2021, Learning Transferable Visual Models From Natural Language Supervision; Minderer 2022, Simple Open-Vocabulary Object Detection with Vision Transformers; Liu 2023, Visual Instruction Tuning.

### self-supervised-learning — Self-supervised learning
goal: train a representation without labels, and find out what it is good for.
train: on the GPU with small images; judged by simple probes on hidden tasks; runs that have collapsed, to be recognized.
- contrastive-learning: pull two views of one image together and push others away (the InfoNCE loss), and see what the temperature and the choice of views do · after: convolutional-classifiers
- self-distillation: learn from a slowly moving copy of oneself, and show what keeps all outputs from becoming equal · after: contrastive-learning, knowledge-distillation, weight-averaging
- masked-image-modeling: hide most patches and predict them, and say what this teaches that matching views does not · after: vision-transformers
- linear-probing: judge a frozen representation by a linear layer and by nearest neighbors, under fixed rules · after: transfer-learning, nearest-neighbors, vision-transformers

### dense-prediction-from-features — Dense prediction from frozen features
goal: read places, regions and depth from a backbone that is not trained any more.
train: features of released backbones on one's own photos; light heads on the GPU, against training everything; depth scored after alignment.
- patch-feature-analysis: look at the features of single patches through their principal components, and match patches between images · after: vision-transformers, principal-component-analysis
- frozen-backbone-heads: put a light head for each pixel on frozen features, and compare with training everything · after: semantic-segmentation, linear-probing, patch-feature-analysis
- monocular-depth: predict depth from one image up to scale and shift, with a loss that ignores both, and score it after lining it up with the truth · after: frozen-backbone-heads, least-squares

### images-and-text — Images and text in one space
goal: use words as labels, and know where this fails.
train: on the GPU, a small pair of encoders tuned on captions; one's own photos searched by a sentence; names that were held out of training.
- image-text-contrastive-learning: train an image and a text encoder so that pairs meet (CLIP) · after: contrastive-learning, masked-language-models
- zero-shot-classification: build a classifier out of words, and improve it by better words · after: image-text-contrastive-learning
- open-vocabulary-detection: find and mask things named by free text, and judge it on names never trained · after: zero-shot-classification, detection-transformers

### vision-language-models — Vision–language models
goal: connect an image encoder to a language model, tune the pair within 16 GB, and find out whether it looks at the picture.
train: on the GPU, a small vision–language model tuned in part; token counts and memory by hand; a written critique of a benchmark that can be solved blind.
- visual-tokens: map image features into the space of word tokens by a small projector, and count what they cost · after: image-text-contrastive-learning, vision-transformers, small-gpt
- vision-language-tuning: tune such a pair on questions about images, first the projector, then a part of the whole · after: visual-tokens, supervised-fine-tuning
- blind-baselines: score answers about images with an interval, and measure how many questions a model answers without the image · after: vision-language-tuning, benchmark-scoring, trivial-baselines

## 5 — 3D reconstruction
kind: niche
needs: cv/3, cv/4
goal: rebuild a still scene from photos, by optimization and by one pass of a network, and compare the two honestly.
read: Mildenhall 2020, NeRF; Kerbl 2023, 3D Gaussian Splatting for Real-Time Radiance Field Rendering; Schönberger 2016, Structure-from-Motion Revisited; Wang 2023, DUSt3R; Wang 2025, VGGT; Lin 2025, Depth Anything 3; Zhang 2025, Review of Feed-forward 3D Reconstruction: From DUSt3R to VGGT; Wang 2026, VGGT-Ω.

Open questions: few views and large scenes; when a learned prior may be trusted over measurement; a network that knows when its geometry is wrong; learning geometry without true positions.

### radiance-fields-and-splatting — Radiance fields and Gaussian splatting
goal: fit a scene to photos through a renderer that can be differentiated.
train: one ray and one projected blob by hand; on the GPU, a small scene from one's own photos; judged on views that were held back.
- volume-rendering: compute the color of a ray through a cloud of densities, and its gradient · after: camera-pose, definite-integrals
- neural-radiance-fields: fit a network that answers "which color, how dense" at each point of a scene, and place the samples along a ray where they matter · after: volume-rendering, position-encodings, inverse-transform-sampling, training-loop
- gaussian-splatting: fit a scene by many soft blobs that are projected, sorted and blended, and add or drop blobs · after: volume-rendering, multivariate-gaussian, adam
- novel-view-evaluation: judge a scene by held-out views, with metrics of closeness and of likeness, and tell a good picture from good geometry · after: gaussian-splatting, similarity-alignment

### feed-forward-reconstruction — Reconstruction in one pass
goal: predict cameras, depth and points of many photos with one transformer, and know when to trust it.
train: on the GPU, small pretrained models run and tuned in part, and training on simple synthetic rooms; judged against the classical pipeline.
- pointmap-regression: predict for each pixel its point in space, in the axes of the first camera, and get the cameras back from it · after: monocular-depth, perspective-n-point
- geometric-confidence: let a network say how sure it is of each point, and keep it from being unsure of everything · after: pointmap-regression, probability-calibration, maximum-a-posteriori
- multi-view-transformers: share information within and between photos, and count memory as photos are added · after: pointmap-regression, memory-and-compute-budget
- priors-versus-geometry: compare one-pass and optimized results over number of photos, overlap and texture, and show when a network guesses and does not measure · after: multi-view-transformers, bundle-adjustment, similarity-alignment, research-reports

## 6 — Self-supervised representations
kind: niche
needs: cv/4
goal: train representations of images by prediction in feature space, keep them from collapsing by rule and not by trick, and compare ways of pretraining without fooling anyone.
read: Assran 2023, Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture; Bardes 2021, VICReg; Balestriero 2023, A Cookbook of Self-Supervised Learning; Balestriero 2025, LeJEPA; Siméoni 2025, DINOv3.

Open questions: training without collapse and without tricks; features that are good for the whole image and for each pixel; what captions teach that images alone do not, and the other way round.

### joint-embedding-prediction — Joint-embedding prediction
goal: predict features of hidden parts, and keep the features from becoming trivial.
train: on the GPU with small images; toy data in two dimensions, where a collapse can be seen.
- latent-prediction: predict the features of a hidden region from the visible one, and choose regions that teach something · after: masked-image-modeling, self-distillation
- representation-collapse: find full and partial collapse in the spectrum of the features, and tie it to the loss that caused it · after: self-distillation, principal-component-analysis
- embedding-regularization: keep features from collapsing by a rule on their spread and shape alone, without a teacher · after: latent-prediction, representation-collapse, whitening

### comparing-pretraining — Comparing ways of pretraining
goal: say which representation is better, for what, and how sure that is.
train: frozen released backbones and small ones of one's own on small data sets; a written judgment of a table from a paper.
- patch-feature-degradation: watch the features of single patches get worse while the global score rises, and counter it · after: patch-feature-analysis, self-distillation
- backbone-comparison: compare ways of learning without labels at equal data, size and tuning, and say which task favors which · after: frozen-backbone-heads, fair-baselines, latent-prediction
- caption-supervision: test on the same tasks what an encoder learns from captions and what from images alone · after: backbone-comparison, image-text-contrastive-learning

## 7 — Failures of vision–language models
kind: crossing
needs: cv/3, cv/4, rl/4
goal: build a test that isolates one failure of a vision–language model, find the part that causes it, and repair it by data, tokens or reward.
read: Tong 2024, Eyes Wide Shut?; Yuksekgonul 2022, When and why vision-language models behave like bags-of-words, and what to do about it?; Li 2023, Evaluating Object Hallucination in Large Vision-Language Models; Karamcheti 2024, Prismatic VLMs; Rahmanzadehgervi 2024, Vision language models are blind; Fu 2025, Hidden in plain sight; Tong 2024, Cambrian-1; Wasi 2026, SpatiaLab; Liu 2025, Visual-RFT; Zheng 2025, DeepEyes.

Open questions: why a model answers wrongly though its eyes hold the answer; space, counting and fine detail in the head of a language model; which encoder to use and how many visual tokens are needed; rewards for looking, not only for answering.

### design-of-vision-language-models — Encoders, captions and token budgets
goal: know what the encoder, the captions it was trained on and its resolution do to the answers.
train: on the GPU, small models that differ in one part, tuned at equal cost; accuracy drawn against the number of tokens.
- visual-token-budget: choose resolution, crops and number of visual tokens for a question, and draw accuracy against cost · after: vision-language-tuning
- vision-encoder-choice: compare encoders inside the same language model, and say what each one sees · after: vision-language-tuning, linear-probing, fair-baselines
- compositionality-tests: show with captions that differ only in order or relation that a model often ignores who does what to whom · after: image-text-contrastive-learning, shortcut-learning

### locating-the-failure — Locating the failure
goal: turn "it fails" into "this part fails, under this condition".
train: synthetic images with one thing changed; probes on inner features; a written chain of evidence for a cause.
- object-hallucination: measure how often a model names what is not there, and what in the data invites it · after: blind-baselines, precision-recall-curves
- minimal-pair-images: make pairs of images that differ in one property, and measure where a model stops seeing it · after: blind-baselines, compositionality-tests
- encoder-versus-language-failure: compare what a probe reads from the image features with what the model says, and place the fault · after: minimal-pair-images, linear-probing
- spatial-reasoning-tests: test left and right, distance, counting and the view of another person, with answers computed from geometry · after: minimal-pair-images, camera-pose

### repairing-perception — Repairing perception
goal: improve sight, and show that sight and not guessing has improved.
train: on the GPU, small vision–language models tuned in part; judged on fresh minimal pairs.
- visual-grounding: make a model point, with boxes or points written as tokens, and score how well it does · after: vision-language-tuning, open-vocabulary-detection
- perception-rewards: train with rewards that check boxes, counts or positions · after: visual-grounding, verifiable-reward-training
- active-cropping: let a model ask for a closer crop, and test whether it uses what it gets · after: perception-rewards, visual-token-budget
- repair-evaluation: show that a gain comes from the image and holds on other tasks · after: perception-rewards, encoder-versus-language-failure, research-reports
