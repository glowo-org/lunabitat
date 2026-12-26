## One template per class

Go back one page and look at the drawings of your weights: column $k$ of your $W$ as a 20×20 picture. This is all your classifier knows about class $k$: a **template**. The score is the picture multiplied by its template pixel by pixel, summed, plus the bias. Ink on a bright pixel raises the score, ink on a dark pixel lowers it.

![A small example, with weights set by hand for the class "cross". The arms of a plus fall on negative weights.](figure:template)

The templates are not average glyphs. Find the cross among yours: it is dark in the four places where the arms of a plus would be. Gradient descent did not learn what each glyph looks like, it learnt what tells it from the other nine. Classify by the nearest class mean instead, which is also one template per class, and you get a little over 80%.

## Every weight is tied to one pixel

Each of the 4000 weights says something like "ink *here* speaks for a plus". That is worth something only because *here* was the same part of the glyph in all 3000 training pictures. What is it worth when the glyph moves?
