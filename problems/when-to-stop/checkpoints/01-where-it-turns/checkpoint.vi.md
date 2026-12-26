---
title: Chỗ mất mát đổi chiều
label_valley: "Epoch $t$ của thung lũng, nơi mất mát thôi giảm và bắt đầu tăng"
label_hump: "Epoch $t$ của ngọn đồi, nơi mất mát thôi tăng và bắt đầu giảm"
---
Đây là mất mát trên tập kiểm định (validation loss) của một lượt huấn luyện. Đường cong thật hơi rung từ epoch này sang epoch khác. Ở đây, có người đã vẽ một đường cong trơn đi qua nó, và tìm ra công thức:

$$
L(t) = {{ show.loss }}
$$

$L$ là mất mát (loss), và $t$ là thời gian kể từ lúc bắt đầu, tính bằng epoch.

![Mất mát trên tập kiểm định của lượt huấn luyện của bạn. Hai trục không ghi số: đường cong đổi chiều ở đâu là điều bạn phải tìm.](figure:your_run)

Lúc đầu mạng học, và mất mát giảm. Sau đó mạng quá khớp (overfitting), và mất mát tăng. Rồi mất mát lại giảm một lần nữa. Một số mạng thật cũng như vậy, và hiện tượng này gọi là **double descent** (giảm hai lần).

Vậy đường cong đổi chiều hai lần:

- ở **thung lũng**, nó thôi giảm và bắt đầu tăng;
- ở **ngọn đồi**, nó thôi tăng và bắt đầu giảm.

## Cần nộp

- Epoch $t$ của thung lũng.
- Epoch $t$ của ngọn đồi.

<!-- hints -->
Ở chỗ đổi chiều, đường cong dốc bao nhiêu?
<!-- /hints -->
