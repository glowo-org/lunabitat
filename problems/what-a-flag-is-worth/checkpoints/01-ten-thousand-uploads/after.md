## Two kinds of pictures have a flag

Of your 10,000 uploads, {{ one.generated }} are generated and {{ one.real }} are real photos. The filter flags some of both:

$$
{{ one.m.generated }} \cdot {{ one.m.hit }} = {{ one.m.right }} \qquad {{ one.m.real }} \cdot {{ one.m.false }} = {{ one.m.wrong }} \qquad {{ one.m.right }} + {{ one.m.wrong }} = {{ one.m.flags }}
$$

![Your 10,000 uploads: the generated ones on the left, the real photos on the right. The coloured parts have a flag.](figure:all_uploads)

The filter is wrong on only {{ mistaken }}% of the real photos. But there are {{ one.times }} times as many real photos as generated pictures. So a small part of the real photos is more than a large part of the generated ones.

Now you see a flag. Cross out all the pictures without one. {{ one.flags }} pictures are left, and {{ one.right }} of them are generated:

![The {{ one.flags }} flagged pictures alone, stretched to the full length.](figure:only_flagged)

$$
P(\text{generated} \mid \text{flag}) = \frac{ {{- one.m.right -}} }{ {{- one.m.flags -}} } = {{ one.m.worth }} {{ one.m.worth_is }}
$$

So most of the flags on this site are wrong.

## The same {{ one.right }} pictures, divided by something else

The slip is to answer {{ one.hit }}, because the filter flags {{ hit }}% of the generated pictures. These are the same {{ one.right }} pictures, but divided by all the *generated* ones:

$$
P(\text{flag} \mid \text{generated}) = \frac{ {{- one.m.right -}} }{ {{- one.m.generated -}} } = {{ one.m.hit }}
$$

To get what a flag is worth, divide them by all the *flagged* ones. This number is called the **precision** of the filter, and {{ one.hit }} is its **recall**. Object detectors are judged by the same two.

## Next

The filter stays as it is. But now it works on a site where generated pictures are not rare.
