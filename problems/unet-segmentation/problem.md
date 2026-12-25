---
title: Segmenting Scenes Pixel by Pixel
subject: cv
rating: 1700
tags: [segmentation, cnn, learning]
similar: [linear-to-cnn, segmentation-iou, keypoint-heatmaps]
skills: [encoder-decoder, segmentation-metrics, cnn-training]
composer: Fable 5.2
reviewer: Opus 5.5
gist: Segment synthetic scenes per pixel with a network trained in PyTorch within a GPU time budget, first an encoder-decoder without skips on discs, squares and stars (mean IoU 0.93), then with thin wires and specks added, where the encoder-decoder of checkpoint 1 falls short and skip connections reach the bar (0.96), then explain in writing why the skips keep thin wires whole (graded by an AI model against a public rubric).
---
A classifier answers one question about a whole picture. **Semantic segmentation** asks it of every pixel: what is this pixel a part of? The answer is a **mask**, one class id per pixel. It is what tells a car where the road ends, and a surgeon where the tumour does.

Each scene here is a 64×64 grey picture with a few shapes on it: **discs**, **squares** and **stars**. They lie on a blotchy, unevenly lit background, under sensor noise. No two are alike in size, proportions or direction; some are lighter than what surrounds them and some darker, and they often touch. Inside, a disc is a flat patch of grey and so is a square: only the outline says which kind a shape is.

You train segmentation networks in PyTorch. Each is handed scenes with their masks to learn from, and has to reach a bar on the masks it predicts for scenes it has not seen. The measure is the mean IoU over the classes (`segmentation-iou`). Training runs on the judge's GPU, within a time budget.

Part of the problem is a short written answer, with no code, in your own words. An AI model grades it against a rubric, which you see before you submit.
