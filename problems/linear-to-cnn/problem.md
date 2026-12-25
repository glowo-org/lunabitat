---
title: From a Linear Classifier to a CNN
subject: cv
rating: 1700
tags: [learning, cnn, classification]
similar: [classify-shapes, max-pool]
skills: [linear-classifier, training-loop, cnn-training, pooling, normalization-layers, generalization]
gist: Softmax regression by hand in numpy on centred glyphs (95%), then a small CNN in PyTorch on glyphs placed anywhere among clutter (97% within a GPU time budget).
composer: Fable 5.2
reviewer: Opus 5.5
---
Every vision model you will read about convolves. This problem lets you find out why, by first building the model that does not.

Each picture shows one of ten **glyphs**: a plus, a cross, a ring, a square, a triangle, two bars lying, two bars standing, an arrow pointing up, an arrow pointing right, a corner. They are bright strokes on a darker background, and no two drawings are alike: the size, the stroke width, the brightness and the contrast vary, the glyph is turned by up to 12° either way, the light falls unevenly across the picture, and there is sensor noise.

You train classifiers for these pictures, within a time budget, and each has to reach an accuracy bar on pictures it has not seen.

The class ids `0..9` are dealt to the ten glyphs anew in every test, so a model has to be trained on the pictures it is handed.
