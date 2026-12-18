{%- set sh = pose.show -%}
## Vào, tác động, ra, một lần nữa

$S$ của bạn cho biết mỗi toạ độ mới được đọc từ các toạ độ cũ như thế nào. Trục $x$ mới hướng {{ dst_axes[0] }}, trục $y$ mới hướng {{ dst_axes[1] }} và trục $z$ mới hướng {{ dst_axes[2] }}:

$$
X' = S X \qquad S = {{ sh.S | tex }}
$$

Bây giờ lấy một điểm có toạ độ mới $X'$ và đi theo ba bước:

$$
X' \ \longmapsto\ S^{-1} X' \ \longmapsto\ R\,S^{-1} X' + t \ \longmapsto\ S\,(R\,S^{-1} X' + t) = S R S^{-1}\,X' + S t
$$

So với $R'X' + t'$:

$$
R' = S R S^{-1} \qquad t' = S t
$$

Phép quay được chuyển ở cả hai phía, vì các điểm đi vào nó và đi ra khỏi nó. Phép tịnh tiến $t$ được cộng vào ở cuối, trong các trục cũ, nên nó chỉ được chuyển một lần.

$S$ của bạn chỉ dời các toạ độ sang chỗ khác và đổi dấu. Để hoàn tác nó, hãy dời chúng về chỗ cũ: nghịch đảo của nó là chuyển vị của nó, $S^{-1} = S^\top$. Một bài sau trong khối này cho thấy những ma trận nào có tính chất này. Với các số của bạn:

$$
R' = \frac{1}{ {{ pose.den }} } {{ sh.N2 | tex }} \qquad t' = {{ sh.t2 | tex }}
$$

![Mỗi phần tử của $R$ đều có trong $R'$, ở một chỗ khác. Một hàng giữ nguyên màu của nó khi dời đi. Một số màu đỏ là số đã đổi dấu.](figure:entries_move)

## Công thức của checkpoint 2, nhìn từ phía bên kia

Các trục mới, viết bằng toạ độ cũ, là một cơ sở. Hãy đặt chúng vào các cột của một ma trận $P$, như mọi khi. Khi đó $P$ biến toạ độ mới thành toạ độ cũ, nên $P = S^{-1}$, và

$$
R' = P^{-1} R\,P
$$

Ở checkpoint 2 bạn đã có $A = P D P^{-1}$. Đó là cùng một mệnh đề, giải theo ma trận kia: ở đó bạn biết ánh xạ trong cơ sở của $P$ và muốn có nó trong cơ sở thông thường, còn ở đây thì ngược lại. Trong cả hai, ma trận bên phải chuyển các toạ độ đi vào sang cơ sở của ma trận ở giữa, và ma trận bên trái chuyển kết quả ra lại.

## Những gì giữ nguyên

$R$ và $R'$ là cùng một phép quay, nên mọi thứ thuộc về bản thân phép quay đều như nhau ở cả hai.

Cộng các phần tử trên đường chéo của mỗi ma trận: cả hai tổng đều bằng ${{ sh.trace }}$. Tổng này được gọi là **vết (trace)**, và với một phép quay, nó xác định góc quay. Một phép đổi cơ sở không bao giờ làm thay đổi nó.

Và trục quay là một đường thẳng trong không gian. Trong các trục cũ, nó chạy dọc theo $({{ turn_axis | join(", ") }})$, và $R$ giữ nguyên vectơ đó. Trong các trục mới, cùng đường thẳng đó chạy dọc theo $S$ nhân với vectơ đó, tức $({{ turn_axis_new | join(", ") }})$, và $R'$ giữ nguyên nó.

![Trục quay (màu tím) là cùng một mũi tên trong cả hai hình. Chỉ có ba toạ độ của nó là khác nhau.](figure:same_axis)

## Một phía, hay cả hai?

Một lỗi hay gặp là chỉ chuyển một phía:

$$
S R = {{ sh.left_only | tex }}
$$

Ma trận này nhận một điểm trong các trục cũ và cho ra kết quả trong các trục mới. Ở đây nó sai, vì chương trình của bạn đưa các điểm của nó vào trong các trục mới.

Nhưng đôi khi chỉ một phía mới đúng. Tư thế (pose) của một máy ảnh trong một thế giới được viết là $X_{\text{cam}} = R\,X_{\text{world}} + t$: toạ độ thế giới đi vào, và toạ độ máy ảnh đi ra. Nếu chỉ máy ảnh nhận các trục mới còn thế giới giữ trục của nó, thì $R' = SR$ và $t' = St$, không có gì ở bên phải. Một bộ nạp đọc các tư thế máy ảnh làm cho OpenCV vào một bộ dựng hình (renderer) xây trên OpenGL làm đúng như vậy.

Vậy trước khi chuyển một ma trận, hãy hỏi hai câu. Các vectơ đi vào nằm trong những trục nào? Các vectơ đi ra nằm trong những trục nào? Mỗi phía thay đổi thì nhận một ma trận riêng.

## Tiếp theo

Trong cả ba checkpoint, hai cơ sở đều được cho sẵn. Checkpoint cuối quay về câu hỏi của hình mở đầu: một ánh xạ trông như thế nào trong một cơ sở hợp với nó.
