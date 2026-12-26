## Start from the flags you want

Take 10,000 uploads again. The new filter flags {{ three.right }} of the {{ one.generated }} generated pictures, as before. The more real photos it flags, the smaller the share of right flags. So at the limit, these {{ three.right }} are exactly {{ want }}% of all the flags:

$$
\frac{ {{- three.m.right -}} }{ {{- three.m.want -}} } = {{ three.m.flags }} \text{ flags} \qquad {{ three.m.flags }} - {{ three.m.right }} = {{ three.m.wrong }} \text{ of them on real photos}
$$

There are {{ one.real }} real photos, so in every 1,000 of them the filter may flag

$$
1000 \cdot \frac{ {{- three.m.wrong -}} }{ {{- one.m.real -}} } = {{ three.m.need }} {{ three.m.need_is }}
$$

![What a flag is worth on the first site, for a filter that flags fewer or more real photos. Gray: the old filter. Green: the new one.](figure:worth_by_mistakes)

Follow the curve from the left. Without any mistake, every flag is right. But a few mistakes in every 1,000 real photos are enough to make it fall, because almost all the uploads are real photos.

Could the filter find more generated pictures instead? If it found all {{ one.generated }} of them, and made as many mistakes as the old one, a flag would be worth ${{ one.m.generated }} / ({{ one.m.generated }} + {{ one.m.wrong }}) {{ three.m.all_found_is }}$. That is still less than {{ three.want }}. **When you look for something rare, the mistakes on everything else decide what a sign is worth.**

## {{ three.may }}% of what?

The condition lets {{ three.may }}% of the flags be wrong. The slip is to let the filter flag {{ three.may }}% of the real photos, {{ three.slip }} of every 1,000. But the first is a share of {{ three.flags }} flagged pictures, and the second would be a share of {{ one.real }} real photos.

## Next

So far the sign came from a program, and there were two possible causes. Now it comes from people, and there are three.
