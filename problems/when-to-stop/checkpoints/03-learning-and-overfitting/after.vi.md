## Thêm một epoch đem lại gì, và lấy đi gì

Hãy lấy độ dốc (slope) của hai phần. Hàm mũ có độ dốc bằng chính nó, và quy tắc chuỗi (chain rule) nhân nó với độ dốc của số mũ, $-\frac{1}{ {{- tau -}} }$:

$$
L'(t) = -\frac{ {{- show.a -}} }{ {{- tau -}} }\,e^{-t/{{ tau }}} + {{ show.b }}
$$

Số hạng đầu là những gì việc học đem lại: mỗi epoch, mất mát (loss) giảm chừng đó. Số hạng sau là những gì quá khớp (overfitting) lấy đi. Tại thời điểm tốt nhất, hai số hạng triệt tiêu nhau:

$$
\frac{ {{- show.a -}} }{ {{- tau -}} }\,e^{-t/{{ tau }}} = {{ show.b }} \quad\Longrightarrow\quad e^{-t/{{ tau }}} = \frac{1}{ {{- show.R -}} }
$$

Lật ngược hai vế. Sau đó logarit đưa số mũ xuống:

$$
e^{t/{{ tau }}} = {{ show.R }} \quad\Longrightarrow\quad t = {{ tau }} \ln {{ show.R }} \approx {{ show.t }}
$$

Tại thời điểm này, mất mát là

$$
{{ show.a }} \cdot \frac{1}{ {{- show.R -}} } + {{ show.b }} \cdot {{ show.t }} \approx {{ show.L }}
$$

![Hai phần của bạn và tổng của chúng, tức là mất mát trên tập kiểm định (xanh dương). Tại thời điểm tốt nhất, một phần giảm nhanh đúng bằng phần kia tăng, nên tổng nằm ngang.](figure:slopes_cancel)

Việc học đem lại ngày càng ít, còn quá khớp lúc nào cũng lấy đi như nhau. Vì vậy trước thời điểm này mất mát giảm, và sau đó mất mát tăng. Đường cong chỉ đổi chiều một lần. Vậy khi một lượt huấn luyện đã đi qua thời điểm này, cả lúc bắt đầu lẫn lúc kết thúc của nó đều không thể thấp hơn.

## Không phải nơi hai phần bằng nhau

Lỗi hay gặp là tìm chỗ hai phần cắt nhau, ở đây là tại khoảng $t = {{ show.cross }}$. Ở đó hai phần bằng nhau. Nhưng dừng hay đi tiếp là câu hỏi về epoch tiếp theo: nó đem lại bao nhiêu, và lấy đi bao nhiêu? Tại chỗ cắt nhau, việc học vẫn đem lại khoảng ${{ show.brings }}$ mỗi epoch, còn quá khớp chỉ lấy đi ${{ show.b }}$.

## Tiếp theo

Ở đây, những gì thêm một epoch đem lại và những gì nó lấy đi là hai phần của một tổng. Ở bước cuối cùng, chúng nằm trong cùng một tích.
