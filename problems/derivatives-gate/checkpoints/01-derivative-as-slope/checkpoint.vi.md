---
title: "Độ dốc: ba lần đo"
label_slope: "Độ dốc của mất mát tại $w = {{ w0 }}$, kèm dấu"
label_dw: "Lần vặn $w$, kèm dấu, làm mất mát giảm ${{ fall }}$"
---
Công thức cho mất mát (loss) của cả một mạng thì quá dài, không thể tính bằng tay. Nhưng bạn đo được mất mát: đặt $w$, cho mạng chạy trên một số mẫu (example), rồi lấy trung bình các mất mát của chúng. Trọng số (weight) của bạn đang ở $w = {{ w0 }}$. Có người đã vặn nó xuống một chút và lên một chút, và mỗi lần đều đo mất mát trên cùng những mẫu đó:

$$
\begin{array}{r|ccc} w & {{ one.ws | join(' & ') }} \\ \hline \text{mất mát} & {{ one.losses | join(' & ') }} \end{array}
$$

![Ba lần đo.](figure:three_measurements)

Hãy lấy độ dốc (slope) của mất mát tại $w = {{ w0 }}$ từ hai lần đo ở hai bên nó, tại ${{ one.ws[0] }}$ và tại ${{ one.ws[2] }}$. Với một lần vặn (turn) nhỏ, hãy coi mất mát là một đường thẳng có độ dốc này.

## Cần nộp

- Độ dốc của mất mát tại $w = {{ w0 }}$.
- Lần vặn $w$, tính từ ${{ w0 }}$, làm mất mát giảm ${{ fall }}$.

Ghi cả hai kèm dấu.
