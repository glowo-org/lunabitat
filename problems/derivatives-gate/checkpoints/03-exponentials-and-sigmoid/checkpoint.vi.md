---
title: "Hàm mũ và sigmoid: một mẫu"
label_dL: "Độ dốc của mất mát tính theo $w$, kèm dấu, khi $p = {{ three.p }}$"
label_dw: "Lần vặn $w$, kèm dấu, đưa $p$ từ ${{ three.p }}$ đến ${{ three.q }}$"
---
Nhiều mạng không chia điểm số (score) cho gì cả. Hãy lấy một mạng như vậy. Với mỗi mẫu (example), nó trả lời có hoặc không, và $w$ góp vào điểm số theo cách đơn giản nhất:

$$
z = x\,w + b \qquad\qquad p = \frac{1}{1 + e^{-z}}
$$

$x$ là đặc trưng (feature) được nhân với $w$. Mọi thứ khác trong điểm số đều bị đóng băng (freeze), và $b$ là tất cả những thứ đó gộp lại. $p$ là xác suất mà mạng dành cho câu trả lời "có".

Hãy lấy một mẫu khác. Đặc trưng của nó là $x = {{ x }}$. Mạng cho $p = {{ three.p }}$, nhưng câu trả lời đúng là "{% if answer == "yes" %}có{% else %}không{% endif %}". Vậy mất mát (loss) của nó là log-loss ${{ three.loss }}$.

![Xác suất của "có" với mẫu của bạn: bây giờ, và mức cần đạt.](figure:now_and_goal)

Mất mát này thay đổi nhanh đến đâu theo $w$? Và bạn phải vặn $w$ bao nhiêu để $p$ bằng ${{ three.q }}$?

## Cần nộp

- Độ dốc (slope) của mất mát tính theo $w$, tại giá trị hiện tại của $w$.
- Lần vặn (turn) $w$ đưa $p$ từ ${{ three.p }}$ đến ${{ three.q }}$.

Ghi cả hai kèm dấu.
