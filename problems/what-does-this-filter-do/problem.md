---
title: What Does This Filter Do?
subject: signals
rating: 1000
tags: [filtering, convolution]
similar: [conv2d-same, sobel-magnitude]
skills: [convolution-2d]
gist: "Find the nine weights of a hidden 3x3 filter by sending it pictures: one picture when the exact sums come back, three when the reply is rounded and clipped to 0..255."
composer: Opus 5.6
reviewer: Opus 5.6
---
A camera app has a button called *Enhance*. You press it, and your photo looks sharper. What has the button done to it?

![A photo before and after the button. Between them stands the filter: nine numbers that the app does not show.](figure:button)

Behind the button is a **filter**. It makes each pixel of the new photo from nine pixels of the old one: the pixel at the same place and its eight neighbours. It does this in the same way everywhere, and all it needs for that is nine numbers, its **weights**. When you look at the two photos, you see that the edges have become clearer. You do not see the nine numbers.

But the button takes any picture, not only photos. The goal of this problem is to find out exactly what a hidden filter does, by sending it pictures that you have chosen for this.

This is a real question for networks that enlarge photos. They learn from pairs: a photo, and the same photo made small with a filter that somebody chose. A photo from somewhere else was usually made small in some other way, and nobody wrote down how. On such photos the network does much worse. So people try to find the filter first. There, only the finished photo is left, which makes it harder.

You write Python with numpy. Your function never sees the weights. It gets a function `act`: you give `act` a picture, and it returns what the filter makes of it. You may call it only a few times. So think first about what you want to see.

The pictures are gray, and each is a numpy array of shape `(H, W)`. `picture[y, x]` is the pixel in row $y$, from the top, and column $x$, from the left, both counted from 0. A pixel is a number from 0 (black) to 255 (white).

In *Same-Size 2D Convolution* you get the weights of such a filter and apply it. Here you go the other way. If filters are new to you, solve that one first.
