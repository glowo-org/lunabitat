---
title: Nearest by Distance, Nearest by Angle
subject: linalg
rating: 900
tags: [linear-algebra, matching, features]
similar: [ncc-matching]
skills: [dot-product]
gist: Lengths, distance, cosine similarity and angle of small integer descriptors, then the nearest of three candidates by distance and by cosine.
composer: Fable 5.2
reviewer: Opus 5.5
---
Matching in vision rarely compares pixels. First, each thing to match (a patch around a keypoint, a face, a whole photo) is turned into a **descriptor**: a list of numbers, 128 of them for SIFT. Things that look alike get lists that are alike. So finding a match means: of all the stored descriptors, which one is *nearest* to the new one?

A descriptor is a vector, so you can draw it as an arrow. Look at a query $q$ and two stored descriptors $a$ and $b$ in the plane:

![The same three arrows, measured in two ways.](figure:two_rulers)

Which one is nearer to $q$? That depends on the ruler. By the **distance** between the tips it is $a$; by the **angle** between the arrows it is $b$.

Vision code uses both rulers, and on the same data they can give different matches. The goal of this problem is to know what each of them measures, and why they can disagree. Both come from one small sum, the **dot product**, which you work out by hand.

Your descriptors have 3 or 4 entries, all small whole numbers; with 128 entries the formulas are the same. There is no code to write: you type numbers into a form, and every attempt gets new ones.
