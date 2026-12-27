## A hundred labels moved the whole fit

You did not need a better formula. The one of the project is right, and only its number $c$ was wrong. The program had $c = 2144$. Without the 100 labels that do not fit, it is $c = 1517$:

![The errors on the 400 new boxes: the true distance minus the prediction. Left, every person is nearer than the program says.](figure:before_and_after)

Where did 2144 come from? Look at the errors that the program made on the labels:

![The errors of the program on the 600 labels: the label minus what the model says. Blue: 500 errors, all below 0. Orange: the other 100, all above 0.](figure:errors)

The 100 labels with an error above 0 are much too large for their boxes, many by more than 20 m. Least squares adds up the **squares** of the errors, so an error of 30 m counts 900 times as much as an error of 1 m. An error that falls from 30 m to 29 m makes the sum smaller by 59. One that grows from 1 m to 2 m makes it larger by only 3. So the fit moves up, towards the 100 labels and away from the other 500. It ends in between, and there it is wrong for everybody.

## Without the squares

The sum that a fit makes as small as possible is called its **loss**. The project uses the **squared loss**. The **absolute loss** adds up the sizes of the errors, without squaring them.

Start from the program's fit and make all its distances a little smaller. 500 errors shrink and 100 grow, on average by about the same amount, so the sum falls. How large an error is does not matter here, only on which side it lies. So the fit moves down until it stands among the 500 labels: $c = 1545$, and its predictions are 0.51 m off. That passes too.

So the absolute loss protects a fit from some wrong labels. But it does not tell you that they are there, or why.

## Throwing out the largest errors

You can also leave out the largest errors and fit again. But how many? Leave out the largest tenth, and the predictions are 0.80 m off. Leave out the largest sixth, and they are 0.50 m off. So you must already know that so many labels are wrong.

The size of an error does not say which ones they are either, because the wrong labels have pulled up the fit that you measure from. Here a wrong label may be only 6 m off, and a good one 16 m.

## Next

The model is right now. But the file still holds the 100 labels that do not fit it.
