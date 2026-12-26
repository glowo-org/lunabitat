## Cả ba gặp cùng một lớp sương mù

![Trong 1 000 người đi bộ, những người mà mọi thiết bị ở lối sang đường đều bỏ sót: trong sương mù (đậm) và khi trời quang (nhạt).](figure:what_is_left)

Với ba camera, mỗi thời tiết có ba thừa số:

$$
\begin{aligned} \text{trong sương mù:} \quad & {{ two.in_fog }} \cdot {{ two.qa }}^3 = {{ four.fog_three }} \\ \text{khi trời quang:} \quad & {{ two.in_clear }} \cdot {{ two.ra }}^3 = {{ four.clear_three }} \end{aligned}
$$

Cộng lại được {{ four.three }}, tức {{ four.three_people }} trong 1 000 người đi bộ. Khi trời quang, bây giờ hầu như không ai bị bỏ sót. Gần như tất cả những người vẫn bị bỏ sót đều sang đường trong sương mù, nơi cả ba camera cùng kém một lúc.

Cảm biến nhiệt (heat sensor) bỏ sót {{ heat }}% trong sương mù và {{ heat }}% khi trời quang. Với nó, thời tiết nào cũng như nhau. Vì vậy một lần bỏ sót của A, tuy cho bạn biết thêm về thời tiết, không cho bạn biết gì về cảm biến. Hai thiết bị độc lập (independent) khi xét tất cả người đi bộ, và bạn được dùng tích rút gọn:

$$
1000 \cdot {{ two.a }} \cdot {{ four.s }} = {{ four.thermal }}
$$

Khi đứng một mình, cảm biến kém hơn camera: nó sẽ bỏ sót {{ four.sensor }} trong 1 000 người đi bộ, còn A bỏ sót {{ three.a_people }}. Nhưng nó tốt đúng ở nơi camera kém: trong sương mù nó bỏ sót {{ heat }}%, còn camera nào như A cũng bỏ sót {{ a_fog }}%. Vì vậy, đặt bên cạnh A, nó giúp được nhiều hơn hai camera nữa.

## Hãy hỏi vì sao nó thất bại

Lỗi hay gặp là dùng tích rút gọn cho cả ba camera: $1000 \cdot {{ two.a }}^3 {{ four.cubed_is }}$. Phần mở đầu cũng đã tính camera thứ ba theo cách đó. Cách này chỉ đúng nếu không có gì làm các camera cùng thất bại một lúc.

Vì vậy, trước khi đặt thiết bị thứ hai bên cạnh thiết bị thứ nhất, đừng chỉ hỏi nó thất bại thường xuyên đến mức nào. Hãy hỏi vì sao nó thất bại. Trong sương mù dày, cảm biến nhiệt thật cũng không nhìn được xa như bình thường, nên với chúng bạn cũng hãy hỏi câu đó.

Với các mạng bỏ phiếu cho một bức ảnh cũng vậy. Nếu đã học từ cùng những bức ảnh, chúng thường sai ở cùng những ảnh mới, và khi đó việc bỏ phiếu không sửa được lỗi của chúng.

Bạn được nhân hai xác suất với nhau khi biến cố (event) này không cho bạn biết gì về biến cố kia. Nếu chúng có một nguyên nhân chung (common cause), hãy đi theo một đường cho mỗi trạng thái của nguyên nhân: trạng thái này phổ biến đến đâu, nhân với hai xác suất trong trạng thái đó. Rồi cộng các đường đi lại.

## Tiếp theo

Ở đây bạn đã tự tay đi theo từng đường. Trong *Keep the Worlds That Fit*, bài để luyện tiếp theo, bạn viết một hàm trả lời được mọi câu hỏi thuộc loại này.
