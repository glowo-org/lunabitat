## Dung hoà giữa ba điểm ảnh

![Luồng của bạn là chấm xanh lá. Nó không nằm trên đường nào trong ba đường thẳng. Mỗi thanh tím là đường ngắn nhất từ chấm tới một đường thẳng. Thanh nào rất ngắn có thể bị chấm che mất.](figure:first_fit)

Không luồng (flow) nào khớp được với cả ba điểm ảnh cùng lúc. Luồng dung hoà cả ba tốt nhất là nghiệm của hệ phương trình chuẩn (normal equations) $A^\top A\,f = A^\top b$:

$$
{{ k1.N | tex }} f = {{ k1.r | tex }} \qquad f = {{ k1.flow | tex }}
$$

Ở điểm ảnh nào nó cũng để lại một phần dư (leftover):

$$
e = b - A\,f = {{ k1.b | tex }} - {{ k1.fit | tex }} = {{ k1.e | tex }}
$$

Tổng bình phương các phần dư này là ${{ k1.sse_work }} = {{ k1.sse }}$. Không luồng nào khác có tổng nhỏ hơn.

Lỗi hay gặp ở đây là đi tìm điểm gần ba đường thẳng nhất. Phần dư không phải là độ dài của thanh tím. Nó là độ dài đó nhân với độ dài gradient của điểm ảnh, nên điểm ảnh có gradient dài thì có sức nặng lớn hơn.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *The Line Nobody Is On*.

## Tiếp theo

Vẫn phép khớp đó, nhìn từ phía $b$: một luồng giải thích được những gì, và không giải thích được những gì.
