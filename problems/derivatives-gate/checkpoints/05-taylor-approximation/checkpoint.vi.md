---
title: "Đường thẳng và parabol: một bước huấn luyện"
label_line: "Mất mát sau bước này, theo đường thẳng"
label_par: "Mất mát sau bước này, theo parabol"
label_reach: "Tầm tại $w = {{ w0 }}$, viết dưới dạng số dương"
---
Đây lại là mất mát (loss) của checkpoint 4:

$$
L(w) = {{ five.L }}
$$

Trọng số (weight) của bạn đang ở $w = {{ w0 }}$. Bước huấn luyện tiếp theo vặn nó một lượng ${{ step }}$, nên nó đi tới ${{ five.w1 }}$.

![Mất mát ở gần trọng số của bạn (xanh dương). Bước này bắt đầu từ điểm màu cam.](figure:your_step)

Một chương trình huấn luyện không có đường cong này. Nó chỉ biết những gì tính được tại chỗ trọng số đang đứng. Từ đó, người ta có thể dự báo bước này sẽ đem lại gì. Hãy lấy hai dự báo như vậy. Cả hai bắt đầu tại $w = {{ w0 }}$, và ở đó chúng khớp với đường cong:

- **đường thẳng** khớp ở mất mát và độ dốc (slope);
- **parabol** khớp ở mất mát, độ dốc, và độ dốc của độ dốc.

Đi càng xa, hai dự báo càng khác nhau. **Tầm (reach)** là bước dài nhất từ $w = {{ w0 }}$, lên hay xuống, mà sau đó hai dự báo cách nhau không quá ${{ limit }}$.

## Cần nộp

- Mất mát sau bước tới $w = {{ five.w1 }}$, theo đường thẳng.
- Mất mát sau cùng bước đó, theo parabol.
- Tầm tại $w = {{ w0 }}$, viết dưới dạng số dương.
