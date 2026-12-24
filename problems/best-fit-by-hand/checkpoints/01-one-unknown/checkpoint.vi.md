---
title: Một ẩn
label_g: "Độ lợi $g$ đưa $g\,a$ tới gần $b$ nhất, với $a = {{ a | tex }}$ và $b = {{ b | tex }}$"
label_left: "Phần dư $b - g\,a$ của độ lợi đó: điểm ảnh 1 ở ô trên cùng, điểm ảnh 4 ở ô dưới cùng"
---
Hai bức ảnh dùng để ghép thành ảnh toàn cảnh (panorama) có một phần chồng lên nhau, và ở đó chúng chụp cùng một phần của cảnh. Nhưng một ảnh được phơi sáng lâu hơn nên sáng hơn. Trước khi trộn hai ảnh, bộ ghép ảnh (stitcher) nhân một trong hai ảnh với một số, gọi là **độ lợi (gain)** $g$, để chúng khớp nhau.

Đây là một mảnh ảnh (patch) nhỏ của phần chồng nhau, gồm bốn điểm ảnh, trong mỗi bức ảnh:

![Mảnh ảnh của bạn trong ảnh 1 và trong ảnh 2. Mỗi ô là một điểm ảnh, kèm độ sáng của nó. Số nhỏ ở góc là số thứ tự của điểm ảnh.](figure:two_patches)

Bộ ghép ảnh nhân ảnh {{ scaled }} với $g$ để nó khớp với ảnh {{ other }}. Hãy viết hai mảnh ảnh thành vectơ, bắt đầu từ điểm ảnh 1: $a$ lấy từ ảnh {{ scaled }} và $b$ lấy từ ảnh {{ other }}:

$$
a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

Đúng ra một độ lợi phải dùng được cho mọi điểm ảnh, $g\,a_i = b_i$. Nhưng riêng điểm ảnh $i$ thì đòi độ lợi $b_i / a_i$, và các điểm ảnh của bạn đòi {{ gain.asks }}. Đây là bốn phương trình cho một ẩn, và không độ lợi nào thoả mãn được cả bốn.

## Phần dư ngắn nhất

Dù bạn chọn độ lợi nào, ở mỗi điểm ảnh vẫn còn lại một phần dư (leftover). Các phần dư đó hợp thành một vectơ, $e = b - g\,a$. Bình phương tối thiểu (least squares) chọn độ lợi làm cho $e$ **ngắn** nhất có thể, tức là làm cho tổng bình phương $e_1^2 + e_2^2 + e_3^2 + e_4^2$ nhỏ nhất.

![Một mảnh ảnh chỉ có hai điểm ảnh, để vẽ được các vectơ của nó: $a = (2, 1)$ và $b = (5, 5)$. Mọi bội $g\,a$ đều nằm trên đường xám. Từ ba bội trong số đó có mũi tên dẫn tới $b$: đó là phần dư của độ lợi ấy. Mũi tên tím ngắn nhất, và nó vuông góc với đường xám.](figure:shortest_leftover)

## Cần nộp

- Độ lợi $g$ làm cho phần dư ngắn nhất có thể: một số nguyên hoặc một phân số.
- Phần dư $b - g\,a$ của độ lợi đó, theo đúng thứ tự này, giá trị đo được trừ giá trị khớp: điểm ảnh 1 ở ô trên cùng, điểm ảnh 4 ở ô dưới cùng.

<!-- hints -->
Góc vuông trong hình: tích vô hướng nào bằng 0?
<!-- /hints -->

## Ghi chú

Vectơ của bạn có bốn thành phần nên không vẽ được. Nhưng vuông góc thì vẫn là tích vô hướng (dot product) bằng 0.
