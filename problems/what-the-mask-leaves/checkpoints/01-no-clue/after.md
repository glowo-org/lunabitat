## Ask one word at a time

Do not look at the whole text. Look at one word, and ask one question with yes or no: is it a hidden word without a clue?

For a word in the middle, three words have to be hidden: the word itself and the two beside it. They are independent, so the probability of a yes is

$$
{{ show.c }} \cdot {{ show.c }} \cdot {{ show.c }} = {{ show.mid }}
$$

At the ends, two words are enough: ${{ show.c }} \cdot {{ show.c }} = {{ show.end }}$.

Now count 1 for a yes and 0 for a no. Over very many texts, a word in the middle gets a 1 in a share of {{ show.mid }} of them. So on average, it adds {{ show.mid }} to the count. Your text has {{ show.inner }} words in the middle and 2 at the ends:

$$
{{ show.inner }} \cdot {{ show.mid }} + 2 \cdot {{ show.end }} = {{ show.no_clue }}
$$

On average, your program hides {{ show.hidden }} words of a text, and {{ show.no_clue }} of them have no clue.

## But the answers depend on each other

Each word is hidden independently of the others. But the answers of two neighbours are not independent: if word 4 has no clue, then word 5 is hidden for sure. May you add their averages all the same?

![Ten texts that your program could make. Green: hidden words without a clue. On the right they are counted for each text, and below for each place in the text.](figure:rows_and_columns)

Count the green boxes row by row, with the numbers on the right. Or count them column by column, with the numbers below. They are the same boxes, so both sums are {{ show.green }}.

Now divide by the {{ show.texts }} texts. The numbers on the right give the average count of a text. Each number below gives the share of the texts in which this word got a yes. So the average count is the sum of the shares, one for each word. It did not matter that the answers depend on each other.

With more and more texts, each share settles on the probability of a yes for its word. So the average count settles on the sum of these probabilities.

**Averages add, also when the things depend on each other.** Write $E[A]$ for the average of a number $A$ that chance decides. Then for any two such numbers

$$
E[A + B] = E[A] + E[B]
$$

The slip is to treat all words alike: ${{ words }} \cdot {{ show.mid }} = {{ show.all_mid }}$. That forgets that the two words at the ends need only one hidden neighbour.

## Next

One hidden word without a clue is hard. When many hidden words stand in a row, it gets harder: the nearest word that can be seen is far away.
