---
title: The same filter, another site
kind: answer
fields: [worth, quiet]
label_worth: "What a flag is worth on the second site: the probability that a flagged picture is generated, from 0 to 1"
label_quiet: "Take 1,000 pictures that all have no flag, on the second site: how many of them are generated, on average"
---
A second site, where people share wallpapers for their screens, uses the same filter. Here generated pictures are common: {{ common }}% of the uploads are generated, and the others are real photos.

The filter has not changed. It still flags {{ hit }}% of the generated pictures and {{ mistaken }}% of the real photos.

![An upload of the second site. Only the first step is different from the first site.](figure:second_site)

The people who run this site also look at the pictures **without** a flag. They would like to write "real photo" under each of them. But the filter misses some generated pictures, so sometimes this would be wrong.

## What to submit

- What a flag is worth on this site: the probability that a flagged picture is generated. A number from 0 to 1, not a percent.
- Take 1,000 pictures of this site that all have no flag: how many of them are generated, on average. This is a number of pictures, and it does not have to be whole.

<!-- hints -->
Without a flag: which two kinds of pictures?
<!-- /hints -->
