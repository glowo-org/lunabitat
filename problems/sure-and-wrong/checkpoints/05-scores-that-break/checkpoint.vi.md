---
title: Những điểm số làm hỏng chương trình
label_losses: "Log-loss của các ảnh A, B, C và D, từ trên xuống dưới, với các điểm số {% for q in photos %}${{ q.z | num }}$ ({% if q.bird %}có chim{% else %}không có chim{% endif %}){% if not loop.last %}, {% endif %}{% endfor %}"
---
Sau vài bước huấn luyện quá lớn, điểm số (score) của một mạng có thể lên tới hàng trăm. Đây là bốn bức ảnh, mỗi ảnh có nhãn (label) và điểm số mà mạng cho nó:

![Bốn bức ảnh của bạn.](figure:four_photos)

Như trước, log-loss là $-\ln p$ với ảnh có chim và $-\ln(1 - p)$ với ảnh không có chim, trong đó $p = \frac{1}{1 + e^{-z}}$. Một chương trình làm đúng theo định nghĩa này trông như sau:

```python
p = 1 / (1 + np.exp(-z))
loss = -np.log(p) if bird else -np.log(1 - p)
```

Với ảnh {{ show.broken }}, nó in ra `inf`. Lý do nằm ở cách máy tính lưu các con số: chỉ đến khoảng $1.8 \cdot 10^{308}$, và mỗi số chỉ giữ khoảng 16 chữ số. Với {% if show.two %}những điểm số{% else %}một điểm số{% endif %} nằm xa như vậy ở phía sai, `p` ra đúng bằng 0 hoặc đúng bằng 1, và khi đó chương trình lấy logarit của 0.

Nhưng bản thân mất mát (loss) thì không vô hạn. Với mọi điểm số, nó là một con số bình thường, và với bốn ảnh này bạn tìm được nó.

## Cần nộp

Log-loss của các ảnh A, B, C và D, theo thứ tự này, mỗi số đúng đến bốn chữ số thập phân. Bạn có thể dùng `ln` và `exp`. Nhưng biểu mẫu cũng có những giới hạn đó, nên nó không nhận `exp({{ show.large }})`.

<!-- hints -->
Logarit của một phân số?

<!-- hint -->
Đứng cạnh một luỹ thừa của $e$, khi nào số $1$ còn đáng kể?
<!-- /hints -->
