---
title: Một máy ảnh, trong không gian
label_Pp: "Giả nghịch đảo $P^+$ của $P = {{ P | tex }}$, ma trận sao cho $P^+ p$ là $X$ ngắn nhất có $PX = p$, với mọi $p$: ba hàng, mỗi hàng hai phần tử"
label_X: "Điểm $P^+ p$ với $p = {{ pix | tex }}$: $x$ ở ô trên, $y$ ở ô giữa, $z$ ở ô dưới"
---
Bây giờ điểm nằm trong không gian, $X = (x, y, z)$, và chỉ có một máy ảnh. Từ rất xa, nó vẽ không gian lên ảnh của nó giống như hình vẽ trong *Where the Basis Lands*: bằng một ma trận $P$ có hai hàng và ba cột. Mỗi hàng cho một số đọc (reading), như trước. Vậy máy ảnh báo lại hai con số, là điểm $p = PX$ trên ảnh:

$$
P = {{ P | tex }} \qquad p = {{ pix | tex }}
$$

![Ảnh của máy ảnh của bạn. Ba mũi tên là những gì nó vẽ ra từ một bước dọc theo trục $x$, trục $y$ và trục $z$ của không gian: các cột của $P$. Điểm đen là $p$, nơi nó vẽ điểm của bạn.](figure:your_camera)

Có hai phương trình cho ba ẩn: một bức ảnh không thể cho biết điểm nằm ở đâu trong không gian. Cả một đường thẳng gồm các điểm đều được vẽ tại $p$. Đó là một đường ngắm (line of sight) của máy ảnh.

Trong tất cả các điểm này, hãy lấy điểm gần gốc toạ độ nhất: $X$ ngắn nhất có $PX = p$. Với một ma trận có các hàng độc lập, như $P$ của bạn, giả nghịch đảo (pseudo-inverse) $P^+$ là ma trận cho ra điểm này với mọi $p$: $X = P^+ p$.

Bạn được dùng một điều cho sẵn: điểm ngắn nhất là một tổ hợp của hai hàng của $P$, nên $X = P^\top c$ với một $c$ nào đó có hai phần tử. Trang sau checkpoint này cho thấy vì sao.

## Cần nộp

- $P^+$: ba hàng, mỗi hàng hai phần tử. Gõ phân số như `5/11`.
- Điểm $P^+ p$: $x$ ở ô trên, $y$ ở ô giữa, $z$ ở ô dưới.

<!-- hints -->
Với $P^\top c$, máy ảnh phải báo lại gì?

<!-- hint -->
Ma trận nào đưa $p$ tới $c$? Rồi $c$ tới $X$?
<!-- /hints -->
