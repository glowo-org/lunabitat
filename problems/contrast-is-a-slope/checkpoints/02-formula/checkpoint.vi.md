---
title: Đường cong dưới dạng công thức
label_q1: "Độ dốc của $f(x) = {{ show.f_tex }}$ từ ${{ x0 }}$ đến ${{ x0 }} + h$, với $h = 0.1$"
label_q2: "Độ dốc từ ${{ x0 }}$ đến ${{ x0 }} + h$, với $h = 0.01$"
label_m: "Đạo hàm $f'({{ x0 }})$, con số mà các độ dốc tiến dần về"
---
Bảng cho bạn một giá trị trung bình trên {{ show.run }} mức xám. Muốn có độ dốc (slope) tại đúng một mức xám, bạn cần chính đường cong.

Từ đây trở đi, các mức xám chạy từ 0 (đen) đến 1 (trắng), như code xử lý ảnh thường lưu chúng. Mức xám {{ v[2] }} trong bảng của bạn bây giờ là {{ v[2] }}/255. Đây là công thức đã tạo ra bảng của bạn, trước khi làm tròn:

$$
f(x) = {{ show.f_tex }}
$$

$x$ là một mức xám trong ảnh gốc, và $f(x)$ là mức xám trên màn hình.

Lấy mức xám $x_0 = {{ x0 }}$, và một mức xám thứ hai sáng hơn nó một **bước (step)** nhỏ $h$. Độ dốc từ $x_0$ đến $x_0 + h$ vẫn tính như ở bảng: thay đổi trên màn hình, chia cho thay đổi trong ảnh gốc.

![Trái: đường cong của bạn. Phải: hình vuông nhỏ quanh $x_0 = {{ x0 }}$, phóng to, với bước $h = 0.1$ (cam) và thay đổi trên màn hình (tím).](figure:one_step)

Bây giờ cho bước nhỏ dần: $h = 0.1$, rồi $0.01$, rồi $0.001$, và cứ thế. Hai mức xám tiến lại gần nhau, và độ dốc thay đổi ngày càng ít. Nó tiến dần về một con số.

Con số đó là độ dốc của đường cong **tại** $x_0$. Nó gọi là **đạo hàm (derivative)** của $f$ tại $x_0$, và được viết là $f'(x_0)$.

## Cần nộp

- Độ dốc từ ${{ x0 }}$ đến ${{ x0 }} + h$ với $h = 0.1$, và độ dốc với $h = 0.01$. Đừng làm tròn: cả hai đều là số thập phân ngắn.
- Đạo hàm $f'({{ x0 }})$: con số chính xác mà các độ dốc tiến dần về khi $h$ nhỏ dần về 0.

<!-- hints -->
Độ dốc với bước $h$, khi $h$ chưa là một con số cụ thể?

<!-- hint -->
Thay đổi trên màn hình, sau khi nhân phá ngoặc: mọi số hạng đều có gì chung?
<!-- /hints -->
