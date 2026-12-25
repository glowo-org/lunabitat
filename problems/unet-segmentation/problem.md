---
title: Segmenting Scenes Pixel by Pixel
subject: deep-learning
rating: 1700
tags: [segmentation, cnn, learning]
similar: [linear-to-cnn, segmentation-iou, keypoint-heatmaps]
skills: [u-net, semantic-segmentation]
composer: Fable 5.2
reviewer: Opus 5.6
gist: Segment synthetic scenes per pixel with a network trained in PyTorch within a GPU time budget, first an encoder-decoder without skips on discs, squares and stars (mean IoU 0.93), then with thin wires and specks added, where the encoder-decoder of checkpoint 1 falls short and skip connections reach the bar (0.96), then explain in writing why the skips keep thin wires whole (graded by an AI model against a public rubric).
---
A classifier answers one question about a whole picture. **Semantic segmentation** asks it of every pixel: what is this pixel a part of? The answer is a **mask**, one class id per pixel. It is what tells a car where the road ends, and a surgeon where the tumour does.

Each scene here is a 64×64 grey picture with a few shapes on it: **discs**, **squares** and **stars**. They lie on a blotchy, unevenly lit background, under sensor noise. Size, proportions and direction vary, and shapes often touch. Inside, a disc and a square are both a flat patch of grey: only the outline tells them apart.

![A scene, two small windows of it, and its mask. The windows look the same: one lies in a disc, the other in a square.](figure:scene_and_mask)

To say *what* a pixel belongs to, a network has to look far around it. To draw the mask, it has to know *where* each shape ends. The goal of this problem is to know why the first makes the second hard, and how one network can do both.

You train networks in PyTorch on the judge's GPU, within a time budget, up to a bar on the [mean IoU](concept:segmentation-metrics) of the classes, on scenes they have not seen.

Part of the problem is a short written answer, graded by an AI model against a rubric you see before you submit.
