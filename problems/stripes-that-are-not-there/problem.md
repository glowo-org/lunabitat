---
title: Stripes That Are Not There
subject: signals
rating: 900
tags: [resampling, quality]
similar: [nearest-resize, bilinear-resize, rgb-to-gray, warp-affine, what-does-this-filter-do]
skills: [anti-aliased-downsampling, image-resizing]
after_ac: [anti-aliased-downsampling]
gist: "A short program makes photos four times smaller, and shirts come out with stripes that nobody wears: find out why, and repair it by changing at most two lines."
composer: Opus 5.6
reviewer: Opus 5.6
---
A team trains a network to draw people. The shirts it draws often have broad, wavy stripes, and nobody knows why. So somebody takes one of the pictures that the network learns from, and lays it beside the photo that it was made from.

![Left: the photo. Right: the training picture that a program has made from it, gray and four times smaller. It is drawn as large as the photo here, so you can see its pixels.](figure:shirt)

Look at the shirt. In the photo it has many thin stripes. In the training picture it has a few broad ones, and they bend. The network never sees the photo. It learns the broad stripes as if somebody had worn them.

The program that makes the training pictures is short, and it runs without an error. Faces, walls and trousers come out as they should. Only thin stripes go wrong, on shirts and also on fences.

The goal of this problem is to repair that program, so that a small picture shows nothing that is not in the photo. For this you have to find out where the broad stripes come from.

This matters for almost any network that works with photos, because the photos are usually made smaller first. Many networks that recognise things take pictures of only 224 by 224 pixels. If something goes wrong in that step, no error message tells you, and the network learns what it gets.

You see the whole program, and you may change two of its lines, so there is little to type. You need Python and numpy, and nothing about networks.

A **gray level** is a number from 0 (black) to 255 (white).
