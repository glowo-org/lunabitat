## Một biến cố là một tập các dòng

![Lại là bảng của bạn. Dấu xanh dương: từ đó là {{ a_kind }}. Dấu cam: từ đó bắt đầu bằng `{{ letter }}`. Các dòng xanh lá có ít nhất một dấu.](figure:counted)

Chỉ có đúng một từ tiếp theo. Vậy trong 100 câu, mỗi câu thuộc về đúng một dòng, và bạn được cộng các dòng mà ở đó biến cố (event) xảy ra. Ở đây, biến cố chỉ có thế: một tập các dòng. **Xác suất của nó là tổng các khả năng của những dòng đó**, mỗi dòng một lần:

$$
{{ one.sum }} = {{ one.either }}
$$

Các dòng còn lại, {{ one.rest }}, ứng với những câu mà biến cố không xảy ra. Tất cả các dòng cộng lại là 1, nên bạn thậm chí không cần cộng chúng:

$$
1 - {{ one.either }} = {{ one.neither }}
$$

## Một dòng có hai dấu

Lỗi hay gặp là cộng hai biến cố, thay vì cộng các dòng. Trong bảng của bạn, các {{ kinds }} có tổng là {{ one.A }}, và các từ bắt đầu bằng `{{ letter }}` có tổng là {{ one.B }}. Cộng lại được {{ one.twice }}, và như vậy là thừa, vì {{ one.overlap }} có hai dấu nên được cộng hai lần. Hãy bớt {{ one.overlap_sum }} đi một lần. Với hai biến cố $A$ và $B$ bất kỳ:

$$
P(A \text{ hoặc } B) = P(A) + P(B) - P(A \text{ và } B)
$$

Ở đây $P$ viết tắt cho "xác suất của", và "hoặc" tính cả trường hợp cả hai cùng xảy ra.

Với bảng bị mất, bạn đã biết ba trong bốn số này. Cộng $P(A)$ và $P(B)$ thì các từ có hai dấu được tính hai lần. Vậy $P(A \text{ và } B)$ là phần mà tổng đó vượt quá $P(A \text{ hoặc } B)$:

$$
P(A \text{ và } B) = {{ one.lost_A }} + {{ one.lost_B }} - {{ one.lost_either }} = {{ one.lost_both }}
$$

## Tiếp theo

Đến giờ, dòng nào của bảng cũng có thể được rút. Sắp tới, một số dòng bị gạch bỏ trước khi từ được rút.
