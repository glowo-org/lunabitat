## Hai điểm rơi

{% if turn.frame == "paper" -%}
Trên giấy, với $y$ hướng lên, góc đếm từ trục $x$ về phía trục $y$ tăng dần ngược chiều kim đồng hồ.
{%- else -%}
Trên màn hình, với $y$ hướng xuống, góc đếm từ trục $x$ về phía trục $y$ tăng dần **theo chiều kim đồng hồ** khi bạn nhìn vào.
{%- endif %} Phép quay của bạn đi {{ words.turn_sense }}, nên nó {% if turn.show.t > 0 %}cộng thêm ${{ turn.deg }}^\circ$ vào góc của mọi mũi tên{% else %}bớt đi ${{ turn.deg }}^\circ$ ở góc của mọi mũi tên{% endif %}.

- $e_1$ bắt đầu ở $0^\circ$ và rơi vào góc ${{ turn.show.t }}^\circ$, tại điểm $({{ turn.show.e1 | join(", ") }})$.
- $e_2$ bắt đầu ở $90^\circ$ và rơi vào góc ${{ turn.show.t_e2 }}^\circ$, tại điểm $({{ turn.show.e2 | join(", ") }})$.

Đặt cạnh nhau, hai điểm này là hai cột của ma trận, và $K = {{ turn.show.on_basis }}$ rơi vào đúng tổ hợp đó của chúng:

$$
R = {{ turn.show.R | tex }} \qquad R\,K = {{ turn.show.image | tex }}
$$

Với phép quay cộng thêm một góc $\theta$ bất kỳ, cũng hai câu hỏi đó cho ra ma trận trong các bảng công thức:

$$
\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

## Chiều của $y$ quyết định dấu

![Bên trái: phép quay của bạn. $Re_1$ và $Re_2$ là nơi $e_1$ và $e_2$ (mờ) rơi tới. Bên phải: cũng bốn con số đó, vẽ với $y$ hướng ngược lại.](figure:turned)

Ma trận không biết nó sẽ được vẽ ra thế nào. Trên {{ words.turn_other_medium }}, $R$ của bạn quay hình {{ words.turn_other_sense }}. Muốn quay hình {{ words.turn_sense }} ở đó, dấu trừ phải chuyển sang sin còn lại:

$$
{{ turn.show.back | tex }}
$$

Còn trên {{ words.turn_medium }} của bạn, ma trận này chính là lỗi hay gặp. Nó đưa $e_1$ tới $({{ turn.show.back_e1 | join(", ") }})$, tức là đi ${{ turn.deg }}^\circ$ quanh đường tròn theo chiều ngược lại. Nó cũng là một ma trận quay (rotation matrix), nên không con số nào trông sai cả.

Các thư viện cũng khác nhau ở chỗ này: với góc dương, `cv2.getRotationMatrix2D` của OpenCV quay ảnh ngược chiều kim đồng hồ trên màn hình, và dấu trừ của nó nằm ở hàng dưới. Khi không chắc, hãy đưa $e_1$ qua ma trận và xem nó rơi vào đâu.

## Tiếp theo

Phép quay di chuyển tờ giấy mà không nhấc nó lên. Ánh xạ tiếp theo nhấc tờ giấy lên rồi úp mặt nó xuống.
