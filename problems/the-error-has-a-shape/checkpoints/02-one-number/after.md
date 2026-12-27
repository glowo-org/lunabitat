## On day 4, somebody wrote down feet

![The errors of the program, one dot for each label, against two columns of the file. Orange: the labels that do not fit. The dots of one day are spread sideways only so that you can see them all.](figure:two_columns)

Look at the left picture first. Among the small boxes and among the large ones there are labels that fit and labels that do not. So the height does not tell you which is which. The width and the foot do not either. But the day does: all 100 labels that do not fit come from day 4, and day 4 has no others.

And what is wrong with them? If the model holds, the label times the height of the box is about $c$, whether the person is near or far. So fit $c$ twice:

- the five other days give $c = 1517$;
- day 4 alone gives $c = 4976$.

$$
\frac{4976}{1517} \approx 3.28
$$

One metre is 3.281 feet. On day 4 the distances were written down in feet, and the notes of the project say metres. So the notes were wrong about one day. Check what notes say about data, as you check a model.

You can leave day 4 out, or divide its labels by 3.281. Here both give predictions that are 0.50 m off. But the second way keeps the 100 labels, and you can only do it because you found out what is wrong with them.

That last half metre is mostly chance: some people are taller than $H$, others are shorter.

## A model that learns the fault

A common slip is to give the day to the model as well, with a number $c$ of its own for each day. This looks like a great success: on the 600 labels, the mean error falls from 9.0 m to 0.7 m. But for day 4 the model has now learned feet. So it puts the people in the new boxes of day 4 at more than three times their true distance, and over all new boxes the error is 5.6 m, as at the start.

So before you change a model, plot its errors against every column you have, also against those that the model does not use. That is what you did here, and it is called **error analysis**: find the group on which a model fails, guess why, and test the guess.

Wrong labels are common, even in famous data sets: a study of ten of them estimated that on average at least 3.3% of the labels in their test sets are wrong (Northcutt and others, 2021).

*Robust Line Fitting* is a good problem to practise next. Its wrong points lie scattered and have nothing in common, so there is no cause to find, and the fit has to work without them.
