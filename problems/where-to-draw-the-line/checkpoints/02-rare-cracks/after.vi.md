## Vết nứt hiếm đi chỉ làm thay đổi một trong hai số

![Xám: mọi ngưỡng của cây cầu thứ nhất, nối lại bằng một đường. Đen: cũng các ngưỡng đó trên cây cầu thứ hai. Các mũi tên cho thấy A và C đã đi tới đâu.](figure:both_curves)

Hãy lấy ngưỡng (threshold) C. Recall chỉ xét những ảnh có vết nứt. Chúng vẫn như trước, và C lại tìm được {{ C.found }} trong {{ cracks }} vết nứt. Vậy recall không đổi.

Precision xét tất cả các báo động. {{ C.found }} báo động đúng vẫn còn đó, nhưng {{ C.false }} báo nhầm đã thành {{ C.false_there }}:

$$
\frac{ {{- C.found -}} }{ {{- C.found }} + {{ C.false -}} } {{ C.here_is }} \qquad \text{trở thành} \qquad \frac{ {{- C.found -}} }{ {{- C.found }} + {{ C.false_there -}} } {{ C.there_is }}
$$

Vậy A và C rơi thẳng xuống. B ở nguyên chỗ cũ, vì 0 báo nhầm nhân với {{ times }} vẫn là 0.

Mỗi đường trong hai đường này gọi là một **đường precision–recall (precision–recall curve)**. Mỗi ngưỡng là một điểm trên đó, nên nó cho thấy mọi lựa chọn mà mạng này cho bạn. Cả hai đường đều có lúc xuống, có lúc lên, như tỉ lệ báo động đúng trên dải ảnh của bạn. Trên hai cây cầu vẫn là một mạng, vậy mà đường thứ hai xuống thấp hơn nhiều. Vậy một đường như thế không chỉ phụ thuộc vào mạng. Nó còn phụ thuộc vào việc vết nứt hiếm đến đâu.

Với đội sửa chữa (C), đây là tin xấu. Họ muốn ít nhất hai phần ba số báo động là đúng. Trên cây cầu thứ hai, chỉ {{ C.found }} trong {{ C.alarms_there }} báo động của ngưỡng họ chọn là đúng. Muốn được như ý, ở đó họ cần ngưỡng của sở giao thông (B), mà ngưỡng này chỉ tìm được {{ B.found }} trong {{ cracks }} vết nứt. A và B có thể giữ ngưỡng của mình: A vẫn không bỏ sót vết nứt nào, và B vẫn không báo nhầm lần nào. **Hãy chọn ngưỡng trên những bức ảnh mà ở đó vết nứt cũng hiếm như ở nơi bạn sẽ dùng nó.**

## Đừng chia precision cho {{ times }}

Lỗi hay gặp là chia precision cho {{ times }}, vì số báo nhầm gấp {{ times }} lần. Với C, cách đó cho ${{ C.found }}/{{ C.alarms }} \div {{ times }} {{ C.divided_is }}$, quá thấp. Chỉ số báo nhầm mới gấp {{ times }} lần. Số báo động đúng vẫn là {{ C.found }} như trước, và chúng cũng nằm trong tổng số báo động.

## Tiếp theo

*What a Flag Is Worth* hỏi cùng câu hỏi đó nhưng không có điểm số: bạn chỉ biết một chương trình hay sai đến mức nào, và tìm xem báo động của nó đáng tin đến đâu. Trong *Average Precision*, bạn viết đoạn code biến cả một đường như vậy thành một con số.
