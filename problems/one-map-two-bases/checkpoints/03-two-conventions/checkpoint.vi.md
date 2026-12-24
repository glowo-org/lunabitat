---
title: Hai quy ước máy ảnh
label_R2: "Phép quay $R'$ của cùng chuyển động đó trong các trục của {{ dst_name }} ($x$ {{ dst_axes[0] }}, $y$ {{ dst_axes[1] }}, $z$ {{ dst_axes[2] }}), với $R = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ trong các trục của {{ src_name }} ($x$ {{ src_axes[0] }}, $y$ {{ src_axes[1] }}, $z$ {{ src_axes[2] }}): từng phần tử như bạn viết trên giấy, phân số gõ như 2/{{ pose.den }}"
label_t2: "Phép tịnh tiến $t'$ của cùng chuyển động đó trong các trục của {{ dst_name }}, với $t = ({{ pose.t | join(', ') }})$ trong các trục của {{ src_name }}: ba phần tử của nó từ trên xuống dưới"
---
Các chương trình làm việc với máy ảnh đều gắn ba trục vào máy ảnh, nhưng mỗi chương trình gắn một kiểu. Vì vậy, khi chương trình này giao một chuyển động cho chương trình kia, các con số của chuyển động phải được viết lại.

## Hai quy ước của bạn

Một bộ theo dõi (tracker) bám theo một máy ảnh qua một đoạn video. Nó dùng các trục của **{{ src_name }}**: $x$ hướng {{ src_axes[0] }}, $y$ hướng {{ src_axes[1] }} và $z$ hướng {{ src_axes[2] }}. Chương trình của bạn dùng các trục của **{{ dst_name }}**: $x$ hướng {{ dst_axes[0] }}, $y$ hướng {{ dst_axes[1] }} và $z$ hướng {{ dst_axes[2] }}. (ROS là phần mềm mà nhiều robot chạy trên đó.)

![Cùng một máy ảnh, với các trục của bộ theo dõi (trái) và của chương trình của bạn (phải). Máy ảnh nằm ở đỉnh hình chóp và nhìn về phía đáy. Tam giác nhỏ đánh dấu phía trên của bức ảnh.](figure:your_conventions)

Giữa hai khung hình, máy ảnh di chuyển, và bộ theo dõi báo chuyển động đó bằng một phép quay $R$ và một phép tịnh tiến $t$:

$$
R = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad t = {{ pose.t | tex }}
$$

Một điểm của cảnh có toạ độ $X$ trong các trục của máy ảnh ở khung hình thứ nhất thì có toạ độ $RX + t$ trong các trục của máy ảnh ở khung hình thứ hai. Cả hai đều viết theo các trục của {{ src_name }}.

Trong các trục của {{ dst_name }}, vẫn điểm đó có toạ độ khác, gọi là $X'$. Chuyển động vẫn là một, và bạn cần tìm phép quay $R'$ và phép tịnh tiến $t'$ mô tả nó trong các trục này: nếu $X'$ là toạ độ mới của một điểm ở khung hình thứ nhất, thì $R'X' + t'$ phải là toạ độ mới của điểm đó ở khung hình thứ hai.

## Nhiệm vụ

1. Viết phép quay $R'$ của chính chuyển động đó trong các trục của {{ dst_name }}.
2. Viết phép tịnh tiến $t'$ của nó.

## Cần nộp

- $R'$, từng phần tử như bạn viết trên giấy: ba hàng, mỗi hàng ba ô. Gõ phân số như `2/{{ pose.den }}`.
- $t'$: ba phần tử của nó từ trên xuống dưới.

Cả hai phải chính xác.

## Ghi chú

Trước hết, hãy viết ra ma trận $S$ biến toạ độ theo {{ src_name }} thành toạ độ theo {{ dst_name }}, $X' = SX$, rồi thử nó với một điểm mà bạn hình dung được, chẳng hạn một điểm ở ngay trước máy ảnh. $S$ chỉ dời các phần tử sang chỗ khác và đổi dấu, nên gần như không phải tính gì. Bạn chỉ biết chuyển động trong các trục của {{ src_name }}, nên cách làm vẫn như ở checkpoint 2. Hãy cẩn thận xem ma trận nào đứng bên nào.
