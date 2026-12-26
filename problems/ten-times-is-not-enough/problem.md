---
title: Ten Times Is Not Enough
subject: cv
rating: 1200
tags: [edges, hysteresis]
similar: [canny-edges, connected-components]
skills: [canny-edge-detection, connected-components]
assumes: [connected-components]
gist: "Break two programs that follow the weak edge pixels of Canny by sweeps over the picture: return a 12x12 map of strong and weak pixels on which one sweep, then twelve sweeps, forward and backward in turn, each lose a pixel."
composer: Opus 5.6
reviewer: Opus 5.6
---
An edge in a photo is rarely equally clear everywhere. A dark cup stands in front of a bright wall, and its outline is sharp. Further down, in the shade, the same outline is faint.

So a classic edge detector, the **Canny** detector, works with two thresholds. It calls a pixel **strong** when the picture changes a lot there, and **weak** when it changes less, but still clearly. The rest is dropped. A strong pixel is always kept. A weak one may be a faint part of an edge, or just noise. The last step of Canny decides: a weak pixel is kept if a chain of weak pixels joins it to a strong one.

![Before the arrow: a small piece of a photo after the two thresholds. Black is strong, a ring is weak. After the arrow: what the last step of Canny keeps. Green: weak pixels that are kept.](figure:two_thresholds)

To be sure, a program has to follow every chain to its end. But it is tempting to do something simpler: walk over the whole picture, pixel after pixel, and ask at each one the same short question. Such a program is written in five minutes, and it can be right on every picture that its author tries. Still, there are pictures on which it loses a part of an edge. There is no error message. The pixels are just missing.

The goal of this problem is to draw the edge that such a program loses, because it stops looking too early. For that, you have to see how far one walk over the picture can follow a chain.

This is worth learning far beyond edges. In research, the mistakes that cost most are often silent: the program runs, and the numbers look fine. Then one small input that shows the mistake is worth more than ten thousand random ones that do not.

It helps to know what [connected components](concept:connected-components) are, with 8 neighbours. There is only a little code to write: a function that returns a small map. You can type the map by hand.
