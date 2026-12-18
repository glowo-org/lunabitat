{%- set sh = colour.show -%}
## Đọc ma trận theo hàng

$T$ là nghịch đảo của $P$:

$$
T = P^{-1} = {{ sh.T | tex }}
$$

Hãy đọc nó theo hàng, như *Where the Basis Lands* đã đọc một ma trận màu. Mỗi hàng cho biết một toạ độ dùng những kênh nào, và dùng bao nhiêu:

$$
c_1 = {{ sh.luma_formula }} \qquad c_2 = {{ sh.chroma_formulas[0] }} \qquad c_3 = {{ sh.chroma_formulas[1] }}
$$

Cộng các số của hàng thứ nhất: tổng bằng 1. Độ sáng của bạn là một trung bình có trọng số (weighted mean) của các kênh. Cộng các số của hàng thứ hai, hoặc của hàng thứ ba: tổng bằng 0. Đây không phải tình cờ. Một điểm ảnh xám $(1, 1, 1)$ chính là vectơ cơ sở $p_1$, nên toạ độ của nó phải là $(1, 0, 0)$: toàn độ sáng, không có sắc độ. Và một hàng của $T$ nhân với $(1, 1, 1)$ là tổng của hàng đó.

Điều tương tự đúng với mọi vectơ cơ sở. Hàng 1 của $T$ cho 1 với $p_1$ và 0 với $p_2$ và $p_3$. Hàng 2 cho 1 với $p_2$ và 0 với hai vectơ kia. Gói trong một dòng:

$$
T P = I
$$

Vậy mỗi hàng của $T$ đo một toạ độ, và nó bỏ qua hai vectơ cơ sở còn lại.

## Điểm ảnh của bạn

$$
c = T x = {{ sh.c | tex }}
$$

![Cùng một điểm ảnh, viết thành hai danh sách số: các giá trị RGB của nó, và toạ độ của nó trong cơ sở của bạn.](figure:two_lists)

Toạ độ là một công thức pha chế. Lấy ba vectơ cơ sở theo đúng những lượng này, và bạn được lại điểm ảnh:

$$
x = {{ sh.recipe }}
$$

![Điểm ảnh của bạn, dựng lại từ toạ độ của nó. Phần đầu là màu xám: ba thanh bằng nhau. Hai phần sắc độ đẩy các kênh ra xa màu xám đó, kênh thì lên, kênh thì xuống.](figure:recipe)

## Ma trận nào đi chiều nào

$P$ và $P^{-1}$ rất dễ nhầm, vì $P$ là "ma trận của cơ sở mới". Hãy nhớ các cột của nó là gì: các vectơ cơ sở mới, viết theo RGB. Vậy $P$ cho ra các số RGB, và phải đưa vào nó toạ độ:

$$
\text{toạ độ} \ \xrightarrow{\ P\ }\ \text{RGB} \qquad\qquad \text{RGB} \ \xrightarrow{\ P^{-1}\ }\ \text{toạ độ}
$$

Nếu bạn đưa các số RGB của mình vào $P$, bạn được $Px = ({{ sh.Px | join(", ") }})$. Đó là giá trị RGB của một điểm ảnh khác, điểm có độ sáng {{ colour.x[0] }} và sắc độ {{ colour.x[1] }} và {{ colour.x[2] }}.

Tích vô hướng (dot product) của $x$ với các vectơ cơ sở cũng không phải là toạ độ của nó. Chúng là $({{ sh.dots | join(", ") }})$, không phải $({{ sh.c | join(", ") }})$. Tích vô hướng chỉ cho ra toạ độ khi các vectơ cơ sở có độ dài 1 và vuông góc với nhau. Các vectơ của bạn thì không. Một bài sau trong khối này nói về những cơ sở như vậy.

## Tiếp theo

Bây giờ bạn đã đi được từ RGB sang độ sáng và sắc độ, và $P$ đưa bạn trở lại. Giữa hai bước đó, bạn có thể làm gì đó với điểm ảnh trong lúc nó được viết theo độ sáng và sắc độ. Checkpoint tiếp theo làm đúng việc đó.
