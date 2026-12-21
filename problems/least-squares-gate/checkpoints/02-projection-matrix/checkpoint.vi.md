---
title: "Phép chiếu: phần không luồng nào giải thích được"
label_P: "Ma trận $P$ chiếu lên mặt phẳng của các cột của $A = {{ win.A | tex }}$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy"
label_e: "Phần của $b = {{ k2.b | tex }}$ mà không luồng nào giải thích được, $e = b - P\,b$: điểm ảnh 1 ở ô trên cùng, điểm ảnh 3 ở ô dưới cùng"
---
Cửa sổ vẫn như cũ, nên $A$ vẫn như cũ:

$$
A = {{ win.A | tex }}
$$

Gọi các cột của nó là $a_1$ và $a_2$: các $I_x$ của ba điểm ảnh, và các $I_y$ của chúng. Dù luồng (flow) là gì, các giá trị khớp $A\,f = u\,a_1 + v\,a_2$ vẫn là một tổ hợp của hai cột này.

Ở khung hình 2, ba điểm ảnh cho $I_t = ({{ k2.it_list }})$, nên

$$
b = {{ k2.b | tex }}
$$

![Các cột của $A$ của bạn thành các mũi tên trong không gian, $a_1$ xanh dương và $a_2$ cam, cùng một mảnh của mặt phẳng chứa mọi tổ hợp của chúng (xám). Vectơ $b$ của khung hình 2 (đen) không nằm trong mặt phẳng đó. Các trục 1, 2 và 3 là ba điểm ảnh, và một đường nét đứt nối mỗi đầu mút với mặt sàn.](figure:second_space)

## Cần nộp

- Ma trận $P$ **chiếu lên mặt phẳng của các cột** của $A$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy. Các phần tử của nó là phân số. Bạn có thể rút gọn hoặc không: biểu mẫu đọc `12/33` và `4/11` là cùng một số.
- Phần của $b$ mà **không luồng nào giải thích được**, $e = b - P\,b$: điểm ảnh 1 ở ô trên cùng, điểm ảnh 3 ở ô dưới cùng.

Cả hai phải chính xác. Checkpoint được chấp nhận khi cả hai đều đúng.
