## Lớp xoá đi điều gì, gradient không mang điều đó

Dù bạn viết lượt tính ngược theo cách nào, nó cũng rút gọn được thành một dòng cho mỗi kênh. Gọi $g = \gamma \cdot dy$ là gradient đi tới $\hat{x}$, và dấu gạch ngang phía trên là trung bình trên $m$ số của kênh:

$$dx = \frac{1}{\sqrt{\sigma^2 + \varepsilon}} \left( g \;-\; \overline{g} \;-\; \hat{x} \cdot \overline{g \, \hat{x}} \right)$$

![Ví dụ của đề, mỗi đầu vào $x$ (xám, bên dưới) một cột, tất cả đã chia cho $\sigma = 2$. Số 8 đi tới đầu vào cuối cùng chỉ còn 3, và các đầu vào khác cũng nhận một phần.](figure:taken_out)

Trước khi được gửi về lớp đứng trước, gradient bị bỏ đi hai thứ:

- **Trung bình của nó.** Cộng cùng một số vào mọi đầu vào của kênh thì lớp này lại trừ số đó đi. Hàm mất mát không thể phụ thuộc vào số đó, nên `dx` có tổng bằng 0 trên cả kênh.
- **Phần dọc theo $\hat{x}$.** Kéo giãn các số của kênh quanh trung bình thì lớp này lại chia độ giãn đó đi (chính xác hoàn toàn khi $\varepsilon = 0$).

Nếu coi trung bình và phương sai là hằng số, code của bạn giữ lại cả hai thứ đó, và trả về 8 cho đầu vào cuối cùng.

Vì vậy, phép tích chập đứng trước lớp này không cần bias. Ở lượt tính xuôi, lớp này xoá mất bias; ở lượt tính ngược, gradient của bias là tổng của `dx` trên kênh, tức là 0. Đó là lý do người ta viết `nn.Conv2d(..., bias=False)` trước một lớp chuẩn hoá.

<!-- page -->

## Khi đem mạng ra dùng

Những gì bạn vừa viết chỉ dành cho lúc huấn luyện. Khi đem mạng ra dùng, kết quả phân loại một ảnh không được phụ thuộc vào những ảnh khác trong lô, và có thể chẳng có lô nào cả. Vì vậy lớp này có chế độ thứ hai, và đó là một hàm khác.

**Khi huấn luyện**, nó làm đúng những gì bạn đã viết, đồng thời giữ một trung bình động (running average) của các trung bình và phương sai nó gặp. Trong PyTorch, sau mỗi lô:

```python
running_mean = (1 - momentum) * running_mean + momentum * batch_mean
running_var  = (1 - momentum) * running_var  + momentum * batch_var     # here PyTorch divides by m - 1
```

với `momentum = 0.1`, bắt đầu từ trung bình 0 và phương sai 1. Hai số này không phải tham số: không gradient nào đi tới chúng.

**Khi đem mạng ra dùng** (`model.eval()`), lớp này không tính trung bình hay phương sai nào nữa. Nó lấy trung bình động (running mean) và phương sai động (running variance) đã lưu:

$$y = \gamma \cdot \frac{x - \text{running mean}}{\sqrt{\text{running var} + \varepsilon}} + \beta$$

Bây giờ mọi thứ ở vế phải đều cố định, trừ $x$. Mỗi kênh có bốn số: hệ số nhân, độ dịch, trung bình động và phương sai động. Đầu ra của một ảnh chỉ phụ thuộc vào chính ảnh đó, và với mỗi kênh, lớp này chỉ còn là một phép nhân và một phép cộng.

Huấn luyện bằng hàm này mà dùng bằng hàm kia được, chỉ vì đến cuối quá trình huấn luyện, trung bình động và phương sai động đã khớp với trung bình và phương sai của các lô.

## Tiếp theo

Đến giờ bạn mới có một lớp đứng riêng, và chưa có gì cho thấy vì sao mạng cần nó. Tiếp theo, bạn huấn luyện một mạng sâu, lúc đầu không có lớp này, sau đó thì có. Trong PyTorch, nó là `nn.BatchNorm2d`, với đủ cả hai chế độ.
