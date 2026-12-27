---
title: One number
kind: answer
fields: [factor]
label_factor: "The number by which the labels that do not fit have to be divided"
label_factor_accepted: "within 2% of the exact number"
tolerance: 0.0154
---
Your predictions are good now, but the file is not. The next person who fits a model to it will have the same trouble. So it has to be repaired.

Here are the errors of all 600 labels once more, this time with the right $c$:

![The errors of the 600 labels with $c = 1517$. An error is the label minus what the model says.](figure:errors_now)

The labels with an error near 0 (blue) are fine. All the others (orange) have the same fault. It is so regular that one number repairs them all: divide each of these labels by it, and they fit the model as well as the rest does.

Which labels are they, and what happened to them? The number will tell you.

## What to submit

The number by which these labels have to be divided. You may work it out from the data: an answer within 2% of the exact number passes.

<!-- hints -->
With the right $c$, how large should an orange label be?

<!-- hint -->
Do all orange labels give the same number?
<!-- /hints -->
