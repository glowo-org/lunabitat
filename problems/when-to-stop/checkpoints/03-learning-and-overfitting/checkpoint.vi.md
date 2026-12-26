---
title: Học và quá khớp
label_t: "Thời điểm $t$, tính bằng epoch, khi mất mát trên tập kiểm định thấp nhất"
label_L: "Mất mát trên tập kiểm định tại thời điểm này"
---
Hãy xét một lượt huấn luyện khác. Một mô hình đơn giản tách mất mát trên tập kiểm định (validation loss) của nó thành hai phần, vì có hai việc xảy ra cùng lúc:

- Mạng **học**. Những gì nó chưa học được là một phần của mất mát (loss), ${{ show.falling }}$. Phần này nhỏ dần.
- Mạng **quá khớp (overfitting)**. Việc này cộng thêm ${{ show.b }}$ vào mất mát sau mỗi epoch, nên sau $t$ epoch nó đã cộng thêm ${{ show.climbing }}$.

![Hai phần của mất mát trên tập kiểm định của bạn.](figure:two_parts)

Mất mát trên tập kiểm định là tổng của hai phần:

$$
L(t) = {{ show.falling }} + {{ show.climbing }}
$$

Lúc đầu nó giảm, về sau nó tăng. Lượt huấn luyện này không định trước lúc kết thúc.

## Cần nộp

- Thời điểm $t$ mà tại đó mất mát trên tập kiểm định thấp nhất. Nó có thể nằm giữa hai epoch.
- Mất mát trên tập kiểm định tại thời điểm này.

Bạn có thể gõ `ln` và `exp`. Nếu gõ số thập phân, chỉ làm tròn ở bước cuối.

<!-- hints -->
Ở điểm thấp nhất, tổng này dốc bao nhiêu?

<!-- hint -->
Nhìn xem trong số mũ có gì.
<!-- /hints -->
