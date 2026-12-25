---
title: Distance in Units of Spread
subject: probability
rating: 1400
tags: [linear-algebra, motion, matching]
similar: [the-shape-of-a-cloud, fewer-numbers-per-point, descriptor-angles, damped-and-weighted]
skills: [whitening]
gist: "The Mahalanobis distance and whitening, by hand: the plain and the Mahalanobis distance of two detections from a track's cloud, the symmetric whitening matrix with both detections whitened, one of them whitened along the cloud's own axes, and the distance of a third detection after the camera zooms."
composer: Fable 5.2
reviewer: Opus 5.6
---
A tracker follows a person through a video. Before each new frame it predicts where the person will be: a position $\mu$ in the image. It is never sure, so it also keeps a cloud around $\mu$: the places where the person may be. *The Shape of a Cloud* put such a cloud into a covariance matrix $C$, and drew it as an ellipse. A person who walks keeps their direction more surely than their speed, so the cloud is long along the walk and narrow across it.

![The predicted position $\mu$ and the cloud of places where the person may be, with its ellipse (green). The detector found two people, at $a$ and at $b$. The dashed circle around $\mu$ passes through $a$.](figure:which_one)

Then the frame arrives, and the detector finds two people. Which one belongs to the track? The simple rule takes the one nearest to $\mu$ in pixels. Look at the figure: that is $a$, on the circle that leaves $b$ outside. But $a$ stands off the narrow side of the cloud, where the tracker hardly expects anybody. And $b$ stands out along the cloud, where a miss of that size is common.

A ruler in pixels treats every direction alike. The cloud is wide in one direction and narrow in another. The goal of this problem is a distance that knows how the cloud is spread: its unit is the cloud itself, so that "far" means far for this cloud. Trackers such as DeepSORT use it to rule out detections that are too far.

You need the covariance matrix of a cloud, its [principal directions](concept:principal-direction) and its ellipse, as in *The Shape of a Cloud*, the [inverse](concept:matrix-inverse) of a matrix with two rows and two columns, and the eigenvalues and unit [eigenvectors of a symmetric matrix](concept:spectral-theorem), as in *Two Stretches at Right Angles*. You work by hand: you type numbers, vectors and matrices into a form, and every attempt gets another track.

These conventions hold for the whole problem:

- A position is $(x, y)$ in pixels, counted from the centre of the image: $x$ goes to the right and $y$ **down**. Vectors are columns.
- Type a fraction as `47/12` and a root as `sqrt(13)`. A decimal passes too, if it is right to four decimal places.
