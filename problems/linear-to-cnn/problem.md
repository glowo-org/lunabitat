---
title: From a Linear Classifier to a CNN
subject: cv
rating: 1700
tags: [learning, cnn, classification]
similar: [classify-shapes, max-pool]
skills: [convolutional-classifiers, softmax-regression, training-loop, data-augmentation, overfitting]
gist: Softmax regression by hand in numpy on centred glyphs (95%), then a small CNN in PyTorch on glyphs placed anywhere among clutter (97% within a GPU time budget).
composer: Fable 5.2
reviewer: Opus 5.6
---
Almost every vision model you will read about convolves. This problem lets you find out why, by first building the model that does not.

Each picture shows one of ten **glyphs**: a plus, a cross, a ring, a square, a triangle, two bars lying, two bars standing, an arrow pointing up, an arrow pointing right, a corner. They are bright strokes on a darker background. Size, stroke width, brightness and contrast vary, the glyph is turned by up to 12° either way, the light is uneven, and there is sensor noise.

The goal is to know what convolving changes: whether one weight learns something about one pixel, or about a stroke wherever it lies.

You train within a time budget, up to an accuracy bar on unseen pictures. The class ids `0..9` are dealt to the glyphs anew in every test, so train on the pictures you are handed.
