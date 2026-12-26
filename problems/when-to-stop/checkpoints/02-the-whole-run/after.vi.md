## Các chỗ đổi chiều và hai đầu

Mất mát (loss) thấp nhất của một lượt huấn luyện có thể nằm ở đâu? Lấy một thời điểm bất kỳ bên trong lượt đó, nơi độ dốc (slope) khác 0. Ở đó mất mát đang giảm hoặc đang tăng, nên một thời điểm ngay sau hoặc ngay trước nó có mất mát thấp hơn. Chỉ còn lại những thời điểm có độ dốc 0, và hai đầu của lượt huấn luyện, vì mỗi đầu chỉ có thời điểm lân cận ở một phía.

Vậy bạn không cần tính mất mát tại từng epoch trong {{ T2 }} epoch. Với mỗi kế hoạch, chỉ còn lại vài thời điểm. Hãy tính mất mát tại từng thời điểm đó, rồi so sánh:

$$
\begin{array}{r|cccc} & \text{bắt đầu} & \text{thung lũng} & \text{ngọn đồi} & \text{kết thúc} \\ \hline \text{lượt ngắn} & {{ show.L0 }} & \mathbf{ {{- show.Lv -}} } & {% if mode == "climbing" %}\text{–}{% else %}{{ show.Lh }}{% endif %} & {{ show.L1 }} \\ \text{lượt dài} & {{ show.L0 }} & {{ show.Lv }} & {{ show.Lh }} & \mathbf{ {{- show.L2 -}} } \end{array}
$$

Bạn còn có thể bỏ qua ngọn đồi: nó không thể thắng, vì mất mát ở ngay gần đó thấp hơn.

![Cả đường cong. Xanh lá: thời điểm thấp nhất của mỗi kế hoạch. Đường nét đứt nằm ở độ cao của thung lũng.](figure:lowest_of_each)

{% if mode == "climbing" -%}
Lượt ngắn kết thúc trước ngọn đồi, khi mất mát vẫn đang tăng. Vậy thung lũng là thời điểm tốt nhất của nó.
{%- else -%}
Lượt ngắn kết thúc khi mất mát đã giảm trở lại, nhưng vẫn còn cao hơn thung lũng. Vậy thung lũng là thời điểm tốt nhất của nó.
{%- endif %} Lượt dài xuống thấp hơn thung lũng sau epoch {{ show.back }}, và thời điểm cuối cùng là thời điểm tốt nhất của nó. Mất mát thấp nhất của cả lượt huấn luyện gọi là **giá trị nhỏ nhất toàn cục (global minimum)**.

## Độ dốc chỉ thấy những gì ở gần

Lỗi hay gặp là dừng lại ở thung lũng: ở đó độ dốc bằng 0, và mất mát ở cả hai bên đều cao hơn. Nhưng độ dốc chỉ cho bạn biết về những thời điểm ở gần. Nó không cho bạn biết rằng mất mát sẽ thấp hơn ở epoch {{ T2 }}.

Một chương trình theo dõi việc huấn luyện cũng gặp khó khăn này. Thường thì nó dừng khi mất mát trên tập kiểm định (validation loss) không xuống được mức thấp mới nào trong một số epoch. Số epoch này gọi là **độ kiên nhẫn (patience)**. Với độ kiên nhẫn dưới {{ show.patience }} epoch, nó sẽ dừng lượt dài của bạn quá sớm.

## Tiếp theo

Đến giờ, đường cong được cho sẵn. Vì sao mất mát trên tập kiểm định lại có một thung lũng?
