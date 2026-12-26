## Biết xác suất là đủ

Hàm sigmoid là một luỹ thừa có một biểu thức ở bên trong: $p = u^{-1}$, với $u = 1 + e^{-z}$. Độ dốc (slope) bên ngoài là $-u^{-2}$. Độ dốc bên trong là $-e^{-z}$, vì $-z$ có độ dốc $-1$. Quy tắc chuỗi (chain rule) nhân hai độ dốc với nhau, và hai dấu trừ triệt tiêu:

$$
\sigma'(z) = -\frac{1}{(1 + e^{-z})^2} \cdot (-e^{-z}) = \frac{e^{-z}}{(1 + e^{-z})^2}
$$

Bây giờ tách phân số này thành hai:

$$
\sigma'(z) = \frac{1}{1 + e^{-z}} \cdot \frac{e^{-z}}{1 + e^{-z}} = p\,(1 - p)
$$

Phân số đầu là $p$. Phân số sau là phần còn thiếu từ $p$ đến 1, vì hai phân số cộng lại bằng 1. Vậy bạn không cần điểm số (score) vẫn biết được độ dốc ở đó: biết xác suất là đủ.

Tại $z = \ln {{ k }}$, xác suất là ${{ show.pk }}$, và độ dốc là

$$
{{ show.pk }} \cdot {{ show.qk }} = {{ show.slope }}
$$

Lỗi hay gặp là làm mất một trong hai dấu trừ. Khi đó độ dốc ra số âm. Nhưng hàm sigmoid đi lên ở mọi nơi, nên độ dốc của nó không bao giờ nhỏ hơn 0.

Để có độ dốc ${{ show.s }}$, bạn cần $p\,(1 - p) = {{ show.s }}$: hai số có tổng bằng 1 và có tích như vậy. Ở đây ${{ show.s_den }} = {{ show.s_n }} \cdot {{ show.s_n }}$, nên hãy tìm hai số nguyên có tổng là {{ show.s_n }} và có tích là {{ show.s_num }}: {{ show.s_a }} và {{ show.s_b }}. Hai xác suất là ${{ show.u }}$ và ${{ show.v }}$, và điểm số của chúng là logarit của tỉ lệ cược (odds):

$$
{{ show.zu }} \approx -{{ show.z_far }} \qquad {{ show.zv }} \approx {{ show.z_far }}
$$

![Trái: hàm sigmoid. Phải: độ dốc của nó tại mọi điểm số. Xanh lá: hai điểm số của bạn, có độ dốc ${{ show.s }}$. Cam: điểm số $\ln {{ k }}$.](figure:slope_of_the_sigmoid)

## Phẳng ở cả hai đầu

Độ dốc lớn nhất tại điểm số 0, ở đó nó là $\frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}$. Khi ra xa ở cả hai phía, $p$ hoặc $1 - p$ gần bằng 0, nên tích cũng gần bằng 0. Ở đó, điểm số có thể thay đổi nhiều mà xác suất hầu như không đổi.

## Tiếp theo

Trên những đoạn phẳng, mạng rất chắc chắn. Điều gì xảy ra khi nó chắc chắn mà sai?
