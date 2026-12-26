## One path for every cause

Three paths lead to the label "fox", one from each animal:

$$
{{ four.fox_sum }} = {{ four.fox_products }} = {{ four.labelled }}
$$

Only the last one starts at a fox. Divide it by all three:

$$
P(\text{fox} \mid \text{labelled fox}) = \frac{ {{- four.right -}} }{ {{- four.labelled -}} } = {{ four.trust }} {{ four.trust_is }}
$$

So Bayes' rule works for any number of causes. Below the line there is one product for each of them.

![All photos, twice, one column for each animal. Left: the photos labelled “fox”. Right: the photos with a wrong label.](figure:fox_labels)

For the wrong labels, add up the two wrong ones in each row. For the cats that is ${{ four.cat_wrong }}$:

$$
{{ four.wrong_sum }} = {{ four.mislabelled }}
$$

Now compare. Only {{ four.mislabelled_pct }}% of all labels are wrong, but about {{ four.doubt_pct }}% of the labels "fox". There are so many cats and dogs that a few mistakes in every 100 of them are enough to spoil the label of the rare animal. A network that learns from these labels learns its fox in part from cats and dogs. So if you can check only some of the labels, begin with the photos labelled as a rare class.

## Not every row counts the same

The slip is to take the mean of the three error rates: $({{ four.errors }})/3 {{ four.mean_is }}$. This counts the few foxes as much as all the cats. Multiply each rate by the share of its animal first.

## Three questions for every sign

When you see a sign, ask three things. How often does it show with its cause? How often does it show without it? And how common is the cause?

## Next

One sign can still leave you in doubt. Practise next in *Which Machine Pays?*, where you see one sign after another, and each one changes what you believe.
