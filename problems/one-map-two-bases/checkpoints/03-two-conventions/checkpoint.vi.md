---
title: Hai quy ước máy ảnh
label_R2: "Phép quay $R'$ của cùng chuyển động đó trong các trục của {{ dst_name }} ($x$ {{ dst_axes[0] }}, $y$ {{ dst_axes[1] }}, $z$ {{ dst_axes[2] }}), với $R = \tfrac{1}{ {{ pose.den }} } {{ pose.N | tex }}$ trong các trục của {{ src_name }} ($x$ {{ src_axes[0] }}, $y$ {{ src_axes[1] }}, $z$ {{ src_axes[2] }}): từng phần tử như bạn viết trên giấy, phân số gõ như 2/{{ pose.den }}"
label_t2: "Phép tịnh tiến $t'$ của cùng chuyển động đó trong các trục của {{ dst_name }}, với $t = ({{ pose.t | join(', ') }})$ trong các trục của {{ src_name }}: ba phần tử của nó từ trên xuống dưới"
---
## Trục $y$ hướng về đâu?

Mọi chương trình làm việc với máy ảnh đều gắn ba trục vào máy ảnh. Chúng không thống nhất với nhau về cách gắn:

- **OpenCV**: $x$ hướng sang phải, $y$ hướng xuống và $z$ hướng về phía trước, theo hướng máy ảnh nhìn. Điều đó khớp với các điểm ảnh của một bức ảnh, nơi $y$ tăng dần xuống dưới.
- **OpenGL**, và cả Blender: $x$ hướng sang phải, $y$ hướng lên và $z$ hướng về phía sau. Máy ảnh nhìn theo $-z$.
- **ROS**, cho thân một robot: $x$ hướng về phía trước, $y$ hướng sang trái và $z$ hướng lên.

![Một máy ảnh, với các trục của OpenCV và của OpenGL. Hình chóp là phần máy ảnh nhìn thấy: máy ảnh ở đỉnh chóp và nhìn về phía đáy. Tam giác nhỏ đánh dấu phía trên của bức ảnh.](figure:example_conventions)

Mỗi quy ước là một cơ sở của cùng một không gian. Lấy một điểm nằm cách máy ảnh 2 mét về bên phải, cao hơn nó 1 mét và ở trước nó 5 mét. Đó là một điểm duy nhất. Trong OpenCV, toạ độ của nó là $(2, -1, 5)$, còn trong OpenGL là $(2, 1, -5)$.

Chuyển từ quy ước này sang quy ước kia là một phép đổi cơ sở, nên nó là một ma trận. Từ OpenCV sang OpenGL, toạ độ thứ hai và thứ ba đổi dấu:

$$
X' = S X \qquad S = \begin{bmatrix} 1 & 0 & 0 \\ 0 & -1 & 0 \\ 0 & 0 & -1 \end{bmatrix}
$$

Ở đây $X$ chứa toạ độ của một điểm trong các trục cũ, và $X'$ chứa toạ độ của cùng điểm đó trong các trục mới.

## Một chuyển động, viết trong các trục cũ

Một bộ theo dõi (tracker) bám theo một máy ảnh qua một đoạn video. Giữa hai khung hình, máy ảnh di chuyển, và bộ theo dõi báo chuyển động đó bằng một phép quay $R$ và một phép tịnh tiến $t$:

$$
X \ \longmapsto\ R X + t
$$

Một điểm của cảnh có toạ độ $X$ trong các trục của máy ảnh ở khung hình thứ nhất thì có toạ độ $RX + t$ trong các trục của máy ảnh ở khung hình thứ hai. Cả hai đều viết theo quy ước của bộ theo dõi.

Bây giờ một chương trình khác cần chuyển động này, và nó dùng một quy ước khác. Bản thân chuyển động giữ nguyên, còn các con số của nó thay đổi. Bạn cần một phép quay $R'$ và một phép tịnh tiến $t'$ làm cùng việc đó trong các trục mới: với một điểm có toạ độ mới $X'$ ở khung hình thứ nhất, $R'X' + t'$ phải là toạ độ mới của nó ở khung hình thứ hai.

Chuyển động chỉ được biết trong các trục cũ. Vậy con đường là con đường của checkpoint 2:

1. chuyển toạ độ mới $X'$ sang các trục cũ;
2. áp dụng chuyển động ở đó;
3. chuyển kết quả sang các trục mới.

Ví dụ, giả sử một bộ theo dõi báo trong OpenCV rằng máy ảnh đã xoay quanh hướng nhìn của nó (roll) và di chuyển:

$$
R = \begin{bmatrix} \tfrac35 & -\tfrac45 & 0 \\[0.35em] \tfrac45 & \tfrac35 & 0 \\[0.35em] 0 & 0 & 1 \end{bmatrix} \qquad t = \begin{bmatrix} 2 \\ 1 \\ 5 \end{bmatrix}
$$

Ba bước biến nó thành cùng chuyển động đó cho OpenGL:

$$
R' = \begin{bmatrix} \tfrac35 & \tfrac45 & 0 \\[0.35em] -\tfrac45 & \tfrac35 & 0 \\[0.35em] 0 & 0 & 1 \end{bmatrix} \qquad t' = \begin{bmatrix} 2 \\ -1 \\ -5 \end{bmatrix}
$$

Đó vẫn là cùng một cú xoay, cùng một góc. Nhưng bây giờ trục $z$ hướng theo chiều ngược lại, nên trong các con số mới, cú xoay quay theo chiều ngược lại.

## Các quy ước của bạn

Bộ theo dõi của bạn dùng các trục của **{{ src_name }}**: $x$ hướng {{ src_axes[0] }}, $y$ hướng {{ src_axes[1] }} và $z$ hướng {{ src_axes[2] }}. Chương trình của bạn dùng các trục của **{{ dst_name }}**: $x$ hướng {{ dst_axes[0] }}, $y$ hướng {{ dst_axes[1] }} và $z$ hướng {{ dst_axes[2] }}.

![Cùng một máy ảnh với các trục của hai quy ước của bạn: bên trái là của bộ theo dõi, bên phải là của chương trình của bạn.](figure:your_conventions)

Bộ theo dõi báo

$$
R = \frac{1}{ {{ pose.den }} } {{ pose.N | tex }} \qquad t = {{ pose.t | tex }}
$$

## Nhiệm vụ

1. Viết phép quay $R'$ của cùng chuyển động đó trong các trục của {{ dst_name }}.
2. Viết phép tịnh tiến $t'$ của nó.

## Cần nộp

- $R'$, từng phần tử như bạn viết trên giấy: ba hàng, mỗi hàng ba ô. Gõ phân số như `2/{{ pose.den }}`.
- $t'$: ba phần tử của nó từ trên xuống dưới.

Cả hai phải chính xác.

## Ghi chú

Trước hết hãy viết ra ma trận $S$ của hai quy ước của bạn, ma trận thoả $X' = SX$. Rồi thử nó trên một điểm mà bạn hình dung được, chẳng hạn một điểm nằm ngay trước máy ảnh. $S$ này chỉ dời các phần tử sang chỗ khác và đổi dấu, nên có rất ít thứ phải tính. Thay vào đó, hãy cẩn thận xem ma trận nào đứng ở bên nào.
