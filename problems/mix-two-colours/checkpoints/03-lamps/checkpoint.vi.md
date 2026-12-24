---
title: Hai cái đèn
label_a: "Công suất $a$ của đèn U trong $a\,u + b\,v = w$, với $u = {{ lu | tex }}$, $v = {{ lv | tex }}$ và $w = {{ w_tex }}$ (đỏ, xanh lục, xanh lam từ trên xuống dưới)"
label_b: "Công suất $b$ của đèn V"
label_t: "Số đo kênh {{ ct }} $t$ của bức tường ở các công suất đó"
---
Một màu là một vectơ có ba phần tử: đỏ ở trên cùng, xanh lục ở giữa và xanh lam ở dưới cùng.

Hai đèn màu, U và V, chiếu lên một bức tường trắng trong phòng tối, và một camera nhìn vào bức tường. Khi chỉ bật đèn U, ở công suất 1, camera đo được $u$. Khi chỉ bật đèn V, ở công suất 1, nó đo được $v$:

$$
u = {{ lu | tex }} \qquad v = {{ lv | tex }}
$$

Ánh sáng của hai đèn cộng lại với nhau, và số đo của camera tỉ lệ thuận với lượng ánh sáng. Vậy khi đèn U ở công suất $a$ và đèn V ở công suất $b$, camera đo được tổ hợp tuyến tính

$$
a\,u + b\,v
$$

Công suất có thể là bất kỳ số nào từ 0 trở lên: ở công suất 2, đèn sáng gấp đôi; ở công suất 0.5, đèn sáng bằng một nửa.

## Nhiệm vụ

Bạn muốn camera đo được trên tường **{{ target[0] }} ở kênh {{ c1 }}** và **{{ target[1] }} ở kênh {{ c2 }}**. Số đo ở kênh {{ ct }} thì bạn không được chọn: hai công suất quyết định nó. Gọi nó là $t$:

$$
a\,u + b\,v = w = {{ w_tex }}
$$

![Hai đèn của bạn ở công suất 1, và hai số đo bạn muốn có trên tường. Số đo $t$ ở kênh {{ ct }} không cho trước.](figure:your_lamps)

Tìm hai công suất $a$ và $b$, và số đo $t$.

## Cần nộp

$a$ (đèn U), $b$ (đèn V) và $t$ (kênh {{ ct }}).

## Ghi chú

Mỗi kênh cho một phương trình. Phương trình của kênh {{ c1 }} và của kênh {{ c2 }} không chứa $t$.
