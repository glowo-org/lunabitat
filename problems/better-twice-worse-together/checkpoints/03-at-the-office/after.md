## The same weights for both

On a usual day {{ office[1] }} of {{ three.all }} pages are handwritten. So the weights are {{ three.not_w }} for printed pages and {{ three.w }} for handwritten ones, whichever program reads them:

$$
\begin{aligned} \text{A:} \quad &{{ three.not_w }} \cdot {{ one.a1 }} + {{ three.w }} \cdot {{ one.a2 }} = {{ three.fair_a }} \\ \text{B:} \quad &{{ three.not_w }} \cdot {{ one.b1 }} + {{ three.w }} \cdot {{ one.b2 }} = {{ three.fair_b }} \end{aligned}
$$

The share on printed pages is an average for pages of which you know the kind, and people call it a **conditional expectation**. With the weights, these averages give back the whole.

![A usual day at the office, read by A and read by B.](figure:same_widths)

Now each kind of page is as wide on the left as on the right, and in both columns the colour of A stands higher. So more of its box is coloured. This stays true for every mix, as long as both programs get the same one. **With the same weights, a program that is better on every kind is also better overall.** This comparison cannot name the worse one. And if each program were better on one kind, only the mix of the office itself could say which one to take.

The report said {{ three.told_a }} for A and {{ three.told_b }} for B. Both numbers are correct. But each one is about the pages of its own test, and the office scans other pages.

It is the same when a language model is trained with rewards. There, people watch the average reward of its answers. This average has weights too: how many of the prompts were easy, and how many were hard. With more easy prompts it goes up, even if the model has learned nothing. So before you compare two averages, make sure that both have the same weights.

## Over all pages

The slip is to take {{ [office[0], office[1]] | min }}/{{ [office[0], office[1]] | max }} as a weight, one kind of page over the other. A weight is a part of all the pages, so divide by {{ three.all }}. Then the two weights make 1 together.

## Next

If you have not done it yet, practise next in *What a Flag Is Worth*. There one program works on two sites with different mixes of pictures, and you find out how far its answers can be believed on each.
