## Kết quả cho thấy gì

Luồng (flow) bình phương tối thiểu là nghiệm của hệ phương trình chuẩn (normal equations) $A^\top A\,f = A^\top b$. Với cửa sổ của bạn và khung hình 1:

$$
{{ k1.N | tex }} f = {{ k1.r | tex }} \qquad f = {{ k1.flow | tex }}
$$

![Luồng của bạn trong mặt phẳng luồng: mũi tên xanh lá đi từ gốc toạ độ và kết thúc ở chấm xanh lá. Chấm này không nằm trên đường nào trong ba đường thẳng. Mỗi thanh tím là đường ngắn nhất từ chấm tới một đường thẳng. Một thanh rất ngắn có thể bị chấm che mất.](figure:first_fit)

Hãy nhìn hình. Mỗi điểm ảnh muốn luồng nằm trên đường thẳng của riêng nó, và ba đường thẳng không cùng đi qua một điểm. Luồng của bạn nằm bên trong tam giác mà chúng tạo thành. Nó là điểm khớp tốt nhất với ba điểm ảnh khi xét cả ba cùng lúc.

Các phần dư (leftover) cho biết luồng còn cách những gì mỗi điểm ảnh đo được bao xa:

$$
e = b - A\,f = {{ k1.b | tex }} - {{ k1.fit | tex }} = {{ k1.e | tex }}
$$

Trong hình, phần dư của một điểm ảnh là thanh tím của nó: độ dài của thanh, nhân với độ dài gradient của điểm ảnh đó. Một điểm ảnh có gradient dài được tính nhiều hơn: cùng một khoảng cách tới đường thẳng của nó cho một phần dư lớn hơn. Vì vậy bình phương tối thiểu (least squares) thường giữ luồng gần đường thẳng của một điểm ảnh như vậy hơn.

Bình phương của các phần dư cộng lại bằng ${{ k1.sse_work }} = {{ k1.sse }}$. Không luồng nào khác có tổng nhỏ hơn.

Đây là một phép kiểm tra lần nào cũng nên làm. Vectơ phần dư trực giao với cả hai cột của $A$:

$$
{{ k1.check1 }} = 0 \qquad {{ k1.check2 }} = 0
$$

Đó là điều mà hệ phương trình chuẩn nói, khi đọc nó thành $A^\top e = 0$. Checkpoint tiếp theo bắt đầu từ đây.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *The Line Nobody Is On*.

## Tiếp theo

Vẫn phép khớp đó, nhìn từ phía $b$: một luồng giải thích được gì, và không giải thích được gì.
