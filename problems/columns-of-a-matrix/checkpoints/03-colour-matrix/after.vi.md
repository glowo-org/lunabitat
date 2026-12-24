## Một cột cho một đầu vào, một hàng cho một đầu ra

{{ colour_name | capitalize }} thuần là vectơ cơ sở $e_{{ j + 1 }}$, nên màu sau hiệu chỉnh của nó là cột {{ j + 1 }} của $M$, như ở checkpoint 1: $({{ column | join(", ") }})$. Một cột cho bạn biết một đầu vào trở thành gì.

Giờ hãy nhìn một đầu ra. Phần tử {{ channel_name }} của $x_1\,m_1 + x_2\,m_2 + x_3\,m_3$ gom phần tử {{ channel_name }} của từng cột:

$$
\text{kênh {{ channel_name }} sau hiệu chỉnh} = {{ entry_i }}
$$

Trong $M$, ba con số này đứng cạnh nhau: các trọng số của bạn chính là hàng {{ i + 1 }}, $({{ row | join(", ") }})$. **Một hàng cho bạn biết một đầu ra dùng những đầu vào nào, và dùng mỗi đầu vào bao nhiêu.**

![Ba sợi dây đi vào kênh {{ channel_name }} sau hiệu chỉnh, mỗi kênh thô một sợi. Các số trên dây là hàng {{ i + 1 }} của $M$.](figure:row_fan)

Lỗi hay gặp là nhầm hàng với cột. Hàng {{ j + 1 }}, $({{ row_of_colour | join(", ") }})$, là những gì kênh {{ colour_name }} sau hiệu chỉnh dùng, chứ không phải màu mà {{ colour_name }} thuần trở thành.

## Hàng nhân vectơ là một tích vô hướng

Với điểm ảnh thô của bạn, kênh {{ channel_name }} sau hiệu chỉnh là tích vô hướng của hàng {{ i + 1 }} với điểm ảnh đó:

$$
({{ row | join(", ") }}) \cdot ({{ raw | join(", ") }}) = {{ row_dot_raw }} = {{ value }}
$$

Hai hàng còn lại cho hai phần tử còn lại:

$$
M \begin{bmatrix} {{ raw | join(" \\\\ ") }} \end{bmatrix} = {{ M_raw | tex }}
$$

Vậy **mỗi phần tử của ma trận nhân vectơ là tích vô hướng của một hàng với vectơ đó**. Đây vẫn là tổ hợp của các cột như trước, chỉ khác là tính lần lượt từng phần tử. Hãy đọc các cột để thấy ma trận làm gì, và dùng các hàng để tính.

## Tiếp theo

$M$ có ba hàng và ba cột: ba số đi vào, và ba số đi ra. Hai con số này không nhất thiết phải bằng nhau.
