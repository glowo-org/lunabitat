## Nơi đường cong đổi chiều, độ dốc bằng 0

Trước thung lũng, mất mát (loss) giảm, nên độ dốc (slope) của nó âm. Sau thung lũng, mất mát tăng, và độ dốc dương. Ở giữa, tại đáy, độ dốc bằng 0. Trên đỉnh ngọn đồi, nó cũng bằng 0.

Vậy hãy lấy độ dốc tại một epoch bất kỳ, rồi hỏi nó bằng 0 ở đâu. Số ${{ D }}$ dưới dấu gạch giữ nguyên:

$$
L'(t) = {{ show.slope }} = -\frac{3}{ {{- D -}} }\,(t^2 - {{ show.sum }}\,t + {{ show.product }})
$$

Bây giờ hãy tìm hai số có tổng là {{ show.sum }} và có tích là {{ show.product }}. Đó là {{ show.valley }} và {{ show.hump }}, nên

$$
L'(t) = -\frac{3}{ {{- D -}} }\,(t - {{ show.valley }})(t - {{ show.hump }})
$$

và nó bằng 0 tại $t = {{ show.valley }}$ và tại $t = {{ show.hump }}$.

Ở đây, cả hai chỗ đổi chiều đều rơi đúng vào epoch nguyên, nên một bảng ghi mất mát tại mọi epoch cũng cho thấy chúng. Nhưng đường cong cũng có thể đổi chiều ở giữa hai epoch, và khi đó chỉ có độ dốc tìm ra đúng chỗ ấy.

## Đâu là thung lũng?

Độ dốc bằng 0 ở cả hai chỗ, nên chỉ điều đó thì chưa đủ để biết. Hãy nhìn dấu của độ dốc ở hai bên:

![Trái: mất mát của bạn, nằm ngang ở cả hai chỗ đổi chiều. Phải: độ dốc của nó. Nơi độ dốc nhỏ hơn 0, mất mát giảm; nơi độ dốc lớn hơn 0, mất mát tăng.](figure:loss_and_slope)

Tại $t = {{ show.valley }}$, độ dốc đi từ âm sang dương: mất mát giảm, rồi tăng. Đó là thung lũng. Trong toán học, nó là một **cực tiểu địa phương (local minimum)**: thấp hơn mọi thời điểm ở gần. Tại $t = {{ show.hump }}$, độ dốc đi từ dương sang âm. Đó là ngọn đồi, một **cực đại địa phương (local maximum)**.

Lỗi hay gặp là tìm được một chỗ có độ dốc 0 rồi dừng ở đó. Tại $t = {{ show.hump }}$ độ dốc cũng bằng 0, mà ở đó mất mát cao hơn mọi thời điểm ở gần.

## Tiếp theo

Thung lũng thấp hơn mọi thời điểm xung quanh nó. Nó có phải cũng là thời điểm tốt nhất của cả lượt huấn luyện không?
