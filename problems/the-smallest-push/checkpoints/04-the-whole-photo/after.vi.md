## Mọi điểm ảnh đi hết giới hạn của mình

Tính theo độ dốc (slope), những gì một điểm ảnh (pixel) làm không lấy bớt gì của các điểm ảnh khác. Vậy mỗi điểm ảnh thay đổi trọn $\varepsilon$, theo hướng làm điểm số (score) {% if show.stop %}giảm{% else %}tăng{% endif %}. {% if show.stop -%}
Ở đâu độ dốc dương, điểm ảnh tối đi. Ở đâu độ dốc âm, nó sáng lên.
{%- else -%}
Ở đâu độ dốc dương, điểm ảnh sáng lên. Ở đâu độ dốc âm, nó tối đi.
{%- endif %} Với độ dốc 0 thì hướng nào cũng được. Dấu của độ dốc chỉ quyết định hướng. Còn độ lớn của các độ dốc thì cộng lại:

$$
{{ show.pulls }} = {{ show.total }}
$$

Vậy điểm số {% if show.stop %}giảm{% else %}tăng{% endif %} ${{ show.total }}\,\varepsilon$, và nó phải {% if show.stop %}giảm{% else %}tăng{% endif %} ${{ show.z }}$:

$$
\varepsilon = {{ show.e }}
$$

Một màn hình có 255 nấc từ đen đến trắng, và $\varepsilon$ của bạn chỉ bằng {{ show.steps }} nấc. Cú đẩy (push) tốt nhất khi chỉ có hai điểm ảnh sẽ làm một trong hai điểm thay đổi {% if show.about %}khoảng {% endif %}${{ show.large }}$. Khác biệt là bây giờ có {{ show.count }} điểm ảnh cùng góp sức, mỗi điểm một phần rất nhỏ.

![Ba bức ảnh của cùng một biển báo. Không điểm ảnh nào của bức thứ hai và bức thứ ba khác với ảnh của bạn quá $\varepsilon$. Các điểm số được tính theo độ dốc.](figure:three_photos)

Ở bức thứ hai, với mỗi điểm ảnh, một đồng xu quyết định nó sáng lên hay tối đi $\varepsilon$. Khi đó các tác động đi theo cả hai chiều, và chẳng còn lại bao nhiêu: trong 19 trên 20 bức ảnh như vậy, điểm số thay đổi ít hơn {{ show.coin }}. Vậy thứ đánh lừa mạng không phải là độ lớn của thay đổi, mà là hướng của nó.

Goodfellow, Shlens và Szegedy đã cho thấy điều này vào năm 2014 với một bức ảnh gấu trúc. Họ chỉ thay đổi mỗi giá trị đúng một nấc trong 255 nấc này, mỗi giá trị theo hướng mà độ dốc của nó chỉ ra, và mạng gần như chắc chắn rằng nó thấy một con vượn.

## Độ lớn, không phải dấu

Lỗi hay gặp là cộng các độ dốc kèm cả dấu, được ${{ show.signed }}$. Cách đó chỉ đúng nếu mọi điểm ảnh cùng sáng lên. Khi đó chúng cản lẫn nhau.

Vậy gradient trả lời hai câu hỏi: một thay đổi nhỏ làm gì, và thay đổi nhỏ nào làm được nhiều nhất. *Which Way Is Down* là bài nên luyện tiếp: ở đó, bạn đọc chính mũi tên này từ một hình vẽ.
