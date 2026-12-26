## Bỏ đường thẳng đi ngay trên giấy

Độ dốc (slope) của $e^u$ lại là $e^u$, độ dốc của độ dốc cũng vậy, và cứ thế. Tại 0, tất cả đều bằng 1. Bây giờ lấy một số hạng $b\,u^3$. Độ dốc của nó là $3b\,u^2$, độ dốc tiếp theo là $6b\,u$, và độ dốc sau đó nữa là $6b$. Số này phải bằng 1, nên $b = \frac{1}{6}$. Với $u^4$, bạn được $\frac{1}{24}$ theo cùng cách đó:

$$
e^u = 1 + u + \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + \dots
$$

Hai số hạng đầu là đường thẳng. Bỏ chúng đi ngay trên giấy, và khoảng hở (gap) là những gì còn lại:

$$
e^u - 1 - u = \frac{u^2}{2} + \frac{u^3}{6} + \frac{u^4}{24} + \dots
$$

Gần 0, không còn số lớn nào phải triệt tiêu nhau, nên mọi chữ số đều đúng.

`np.expm1(u)` cho $e^u - 1$ với đầy đủ các chữ số. Nhưng bạn vẫn phải trừ $u$ đi, và gần 0 thì phép trừ đó lại làm các chữ số triệt tiêu.

## Chuyển từ cách này sang cách kia ở đâu

Các số hạng thì tốt ở gần 0, còn công thức thì tốt ở xa 0. Hàm của bạn phải chuyển từ cách này sang cách kia ở đâu đó giữa hai vùng.

![Công thức sai bao nhiêu (cam), và các số hạng sai bao nhiêu (tím), với $u$ ở mọi độ lớn. Cả hai trục đi theo luỹ thừa của mười. Dưới đường màu đỏ, mười chữ số là đúng.](figure:where_to_change)

Số hạng đầu tiên mà bạn bỏ đi cho biết bạn đi được bao xa. Với ba số hạng, đến $\frac{u^4}{24}$, bạn bỏ đi $\frac{u^5}{120}$. So với $\frac{u^2}{2}$, nó bằng $\frac{u^3}{60}$, và vẫn ở dưới $10^{-10}$ cho đến khoảng $u = 0.0018$. Nhưng công thức chỉ tốt từ khoảng $0.0015$ trở đi, nên hầu như không có chỗ để chuyển. Với tám số hạng, bạn chuyển ở đâu cũng được, từ đó cho đến khoảng 0.3.

Lỗi hay gặp là dừng lại ở parabol. Muốn có mười chữ số, một mình $\frac{u^2}{2}$ chỉ đủ tốt đến khoảng $u = 3 \cdot 10^{-10}$, mà ở đó công thức còn sai rất nhiều.

Để theo dõi một mô hình thì vài chữ số là đủ, và một số chương trình huấn luyện chỉ dùng $\frac{u^2}{2}$. Nhưng chúng thường tính bằng float32, với khoảng 7 chữ số. Khi đó, với một từ có $u$ vào cỡ $0.00001$, công thức ban đầu thường sai gấp hàng trăm lần chính khoảng hở.

## Tiếp theo

Gần một điểm, một đường cong là đường thẳng của nó, cộng với một parabol nhỏ hơn nhiều, cộng với những số hạng còn nhỏ hơn nữa. Số hạng đầu tiên mà bạn bỏ đi cho biết bạn sai khoảng bao nhiêu.

Vậy là bạn đã có đủ mọi công cụ của khối này. Tiếp theo là *One Weight, Five Questions*: bài đó hỏi mỗi công cụ một lần, không có trợ giúp.
