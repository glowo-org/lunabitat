## Đọc tích từ bên phải

{% if chain.stated4 == "code" -%}
Trong `M @ X`, tức là `{{ chain.last4 }} @ {{ chain.first4 }} @ X`, thừa số sát điểm là ${{ chain.first4 }}$.
{%- else -%}
Trong $MX = {{ chain.last4 }}{{ chain.first4 }}X$, thừa số sát điểm là ${{ chain.first4 }}$.
{%- endif %} Vậy ${{ chain.first4 }}$ tác động trước, dù nó được viết sau. Nó quay điểm, rồi dịch điểm:

$$
R_{{ chain.first4 }}\,X + t_{{ chain.first4 }} = {{ chain.show.turned_X | tex }} + {{ chain.show.t_first4 | tex }} = {{ chain.show.mid4 | tex }}
$$

Đó là vị trí ở giữa. ${{ chain.last4 }}$ đưa điểm đi tiếp từ đó:

$$
R_{{ chain.last4 }} {{ chain.show.mid4 | tex }} + t_{{ chain.last4 }} = {{ chain.show.turned_mid | tex }} + {{ chain.show.t_last4 | tex }} = {{ chain.show.end4 | tex }}
$$

Bạn không cần tính tích ${{ chain.last4 }}{{ chain.first4 }}$ để làm việc này: $({{ chain.last4 }}{{ chain.first4 }})X = {{ chain.last4 }}({{ chain.first4 }}X)$. Bạn có thể đặt dấu ngoặc ở chỗ nào đỡ tốn công nhất, nhưng không được đổi thứ tự các thừa số.

Nếu đọc từ bên trái, tích sẽ đưa điểm qua ${{ chain.last4 }}$ trước. Đó là chuỗi của checkpoint 3, và nó kết thúc tại $({{ chain.show.end3 | join(", ") }})$.

![$X$ (rỗng) qua chuỗi của bạn (mũi tên liền) và qua chuỗi của checkpoint 3 (nét đứt): cả điểm dừng ở giữa lẫn điểm cuối đều khác.](figure:chains)

## Trong thị giác máy tính

Tư thế của camera (camera pose) thường được lưu dưới dạng phép dời hình từ thế giới tới camera. Khi camera di chuyển, visual odometry nhân chuyển động mới vào bên **trái** của tư thế, vì chuyển động đó tác động sau cùng. Nhân nó vào bên phải thì đường đi của camera sai ngay từ khung hình kế tiếp.

Trước khi nhân hai ánh xạ, hãy hỏi xem điểm gặp ánh xạ nào trước, và đặt ánh xạ đó sát điểm.
