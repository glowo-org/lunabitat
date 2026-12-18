---
title: Một ẩn
label_g: "Độ lợi $g$ đưa $g\,a$ tới gần $b$ nhất, với $a = {{ a | tex }}$ và $b = {{ b | tex }}$"
label_left: "Phần dư $b - g\,a$ của độ lợi đó: điểm ảnh 1 ở ô trên cùng, điểm ảnh 4 ở ô dưới cùng"
---
## Hai bức ảnh lẽ ra phải khớp nhau

Hai bức ảnh của một ảnh toàn cảnh (panorama) chồng lên nhau. Ở phần chồng nhau, chúng cho thấy cùng một mảnh của cảnh. Nhưng một ảnh được phơi sáng lâu hơn ảnh kia, nên sáng hơn. Trước khi trộn hai ảnh, bộ ghép ảnh (stitcher) làm cho chúng khớp nhau: nó nhân một ảnh với một số, gọi là **độ lợi (gain)** $g$. Bộ ghép ảnh của OpenCV gọi bước này là bù độ lợi (gain compensation).

Hãy nhìn một mảnh ảnh (patch) nhỏ của phần chồng nhau, gồm bốn điểm ảnh, như mỗi ảnh cho thấy:

![Mảnh ảnh của bạn trong ảnh 1 và trong ảnh 2. Mỗi ô là một điểm ảnh, kèm độ sáng của nó. Các số nhỏ ở góc đánh số các điểm ảnh, từng hàng một.](figure:two_patches)

Bộ ghép ảnh nhân ảnh {{ scaled }} với $g$ để nó khớp với ảnh {{ other }}. Hãy viết mảnh ảnh của ảnh {{ scaled }} thành vectơ $a$ và mảnh ảnh của ảnh {{ other }} thành vectơ $b$, điểm ảnh 1 trước:

$$
a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

Các số được chọn nhỏ để bạn làm được bằng tay, và nhiễu lớn hơn trong một bức ảnh thật. Một bức ảnh thật có giá trị tới 255, và một phần chồng nhau thật có hàng nghìn điểm ảnh.

Nếu hai ảnh chỉ khác nhau ở độ phơi sáng, thì một độ lợi sẽ dùng được cho mọi điểm ảnh:

$$
g\,a_i = b_i \qquad \text{for } i = 1, 2, 3, 4
$$

Đây là bốn phương trình cho một ẩn. Riêng điểm ảnh $i$ đòi độ lợi $b_i / a_i$. Các điểm ảnh của bạn đòi {{ gain.asks }}. Vì có nhiễu nên chúng không khớp nhau, và không độ lợi nào thoả mãn cả bốn phương trình.

![Mỗi điểm ảnh là một điểm: độ sáng của nó trong ảnh {{ scaled }} theo chiều ngang, độ sáng trong ảnh {{ other }} theo chiều dọc. Số cạnh mỗi điểm là số thứ tự của điểm ảnh. Nếu một độ lợi dùng được cho cả bốn điểm ảnh, các điểm sẽ nằm trên một đường thẳng qua gốc toạ độ.](figure:pairs)

<!-- page -->

## Phần dư, và độ lợi tốt nhất

Hãy chọn một độ lợi $g$ bất kỳ. Ở điểm ảnh $i$ nó trượt đi một lượng

$$
e_i = b_i - g\,a_i
$$

Đây là **phần dư (leftover)** của điểm ảnh $i$. Với cả mảnh ảnh, các phần dư tạo thành một vectơ, $e = b - g\,a$. Không độ lợi nào làm $e$ bằng 0. Bình phương tối thiểu (least squares) chọn độ lợi làm $e$ **ngắn** nhất có thể. Độ dài của $e$ nhỏ nhất khi tổng bình phương các thành phần của nó nhỏ nhất:

$$
e_1^2 + e_2^2 + e_3^2 + e_4^2
$$

Đó là độ lợi nào? Hãy nhìn một mảnh ảnh chỉ có hai điểm ảnh, vì các vectơ của nó vẽ được: $a = (2, 1)$ và $b = (5, 5)$.

![Một mảnh ảnh hai điểm ảnh: $a = (2, 1)$ và $b = (5, 5)$. Mọi bội $g\,a$ đều nằm trên đường xám qua $a$. Ba bội được đánh dấu, và từ mỗi bội có một mũi tên dẫn tới $b$: mũi tên đó là phần dư $b - g\,a$. Mũi tên tím là mũi tên ngắn nhất. Nó rời đường thẳng theo một góc vuông.](figure:shortest_leftover)

Khi $g$ thay đổi, điểm $g\,a$ trượt dọc theo đường thẳng qua $a$. Phần dư là mũi tên từ điểm đó tới $b$. Từ bài *Along the Line and Away from It*, bạn biết điểm nào của một đường thẳng gần $b$ nhất: chân đường vuông góc. Vậy độ lợi tốt nhất là độ lợi có phần dư **trực giao (orthogonal)** với $a$:

$$
a \cdot (b - g\,a) = 0
$$

Nhân ra: $a \cdot b - g\,(a \cdot a) = 0$. Rồi giải ra $g$:

$$
g = \frac{a \cdot b}{a \cdot a}
$$

Với hình vẽ, $a \cdot b = 2 \cdot 5 + 1 \cdot 5 = 15$ và $a \cdot a = 2^2 + 1^2 = 5$, nên $g = 3$. Khi đó $g\,a = (6, 3)$, và phần dư là $(5, 5) - (6, 3) = (-1, 2)$. Kiểm tra góc vuông: $(2, 1) \cdot (-1, 2) = -2 + 2 = 0$.

Lập luận này không cần đến việc chỉ có hai điểm ảnh. Vectơ của bạn có bốn thành phần và không vẽ được, nhưng các tích vô hướng (dot product) vẫn làm việc y như vậy.

## Nhiệm vụ

Mảnh ảnh của bạn cho

$$
a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

1. Tìm độ lợi $g$ làm phần dư $b - g\,a$ ngắn nhất có thể.
2. Tìm phần dư đó.

## Cần nộp

- Độ lợi $g$: một số nguyên hoặc một phân số.
- Vectơ phần dư $b - g\,a$: điểm ảnh 1 ở ô trên cùng, điểm ảnh 4 ở ô dưới cùng. Chú ý thứ tự của phép trừ: $b$ trừ $g\,a$, tức giá trị đo được trừ giá trị khớp.

Checkpoint được chấp nhận khi cả hai đều đúng.
