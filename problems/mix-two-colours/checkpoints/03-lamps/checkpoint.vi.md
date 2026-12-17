---
title: Hai cái đèn
label_a: "Công suất $a$ của đèn U trong $a\,u + b\,v = w$, với $u = {{ lu | tex }}$, $v = {{ lv | tex }}$ và $w = {{ w_tex }}$ (đỏ, xanh lục, xanh lam từ trên xuống dưới)"
label_b: "Công suất $b$ của đèn V"
label_t: "Số đo kênh {{ ct }} $t$ của bức tường ở các công suất đó"
---
Một điểm ảnh của camera đo ba con số: bao nhiêu ánh sáng đỏ, xanh lục và xanh lam tới được nó. Đó là một vectơ có ba phần tử. Từ đây trở đi, đỏ ở trên cùng, xanh lục ở giữa và xanh lam ở dưới cùng.

Hai đèn màu, U và V, chiếu lên một bức tường trắng trong một căn phòng tối, và một camera nhìn vào bức tường. Khi chỉ bật đèn U, ở công suất 1, camera đo được $u$. Khi chỉ bật đèn V, ở công suất 1, nó đo được $v$. Các số tính theo đơn vị thô (raw) của cảm biến:

$$
u = {{ lu | tex }} \qquad v = {{ lv | tex }}
$$

Ánh sáng cộng dồn lại, và số đo thô của cảm biến tăng tỉ lệ thuận với ánh sáng. Nên với đèn U ở công suất $a$ và đèn V ở công suất $b$, camera đo được tổ hợp tuyến tính (linear combination)

$$
a\,u + b\,v
$$

Công suất có thể lớn hơn 1 (ở công suất 2, một đèn cho gấp đôi ánh sáng), nhưng không thể âm. Ví dụ, hai đèn đo được $(4, 1, 0)$ và $(0, 2, 3)$, ở công suất 4 và 1, làm bức tường đo được $4\,(4, 1, 0) + (0, 2, 3) = (16, 6, 3)$.

## Nhiệm vụ

Bạn muốn bức tường đo được **{{ target[0] }} ở kênh {{ c1 }}** và **{{ target[1] }} ở kênh {{ c2 }}**. Bạn không chọn số đo kênh {{ ct }}: các công suất quyết định nó. Gọi nó là $t$:

$$
a\,u + b\,v = w = {{ w_tex }}
$$

![Hai đèn của bạn ở công suất 1, và hai số đo bạn muốn trên bức tường. Số đo kênh {{ ct }} $t$ không được cho trước.](figure:your_lamps)

Tìm các công suất $a$ và $b$, và số đo $t$.

## Cần nộp

$a$ (đèn U), $b$ (đèn V) và $t$ (kênh {{ ct }}).

## Cách làm

Ba phần tử cho ba phương trình, mỗi kênh một phương trình, với các ẩn $a$, $b$ và $t$. Hãy nhìn phương trình của kênh {{ c1 }} và phương trình của kênh {{ c2 }}: không có $t$ trong đó. Chúng lại là checkpoint 2. Giải chúng, rồi phương trình của kênh {{ ct }} cho bạn $t$.
