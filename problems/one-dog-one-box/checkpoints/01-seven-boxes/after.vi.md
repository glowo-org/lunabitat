## Mỗi con chó chỉ được tìm thấy một lần

![Danh sách của bạn, từ điểm số cao nhất trở xuống. Xanh lá: IoU mà nhờ đó một hộp nhận được một con chó. Bên dưới ô đó, cột có màu xám: con chó đã thuộc về một hộp, và không hộp nào đến sau nhận được nó nữa.](figure:who_claims)

Hãy nhìn hộp {{ near.n }} và hộp {{ better.n }}. Cả hai đều chồng lên con chó {{ near.dog }} nhiều nhất. Hộp {{ near.n }} đến trước, và IoU {{ near.iou }} của nó là đủ, nên nó nhận con chó này, và chỉ con này thôi. Hộp {{ better.n }} khớp với con chó hơn nhiều, với IoU {{ better.iou }}. Nó vẫn là báo nhầm, vì con chó đã có hộp nhận rồi. **Mỗi con chó chỉ được tìm thấy một lần. Hộp đến sau không thể tìm thấy nó lần nữa, dù khớp đến đâu.**

Sao phải chặt chẽ như vậy? Hãy nghĩ đến một chương trình đếm chó bằng cách đếm hộp. Với chương trình này, hộp thứ hai trên một con chó là thêm một con chó nữa, mà con chó đó không có thật.

Còn vì sao hộp có điểm số cao hơn được đi trước, chứ không phải hộp khớp hơn? Khi mô hình làm việc thật, không có ai vẽ hộp bằng tay, nên không ai thấy được hộp nào khớp nhất. Tất cả những gì ta có là điểm số. Một mô hình tốt cho hộp khớp hơn điểm số cao hơn, và ở đây nó đã không làm được.

Trong các paper, phát hiện đúng gọi là **dương tính thật (true positive)**, còn báo nhầm gọi là **dương tính giả (false positive)**.

## Con chó bên cạnh con đã được nhận

Hộp {{ between.n }} chồng lên con chó {{ between.dog }} nhiều nhất, với IoU {{ between.iou }}, mà {{ between.dog }} đã được nhận rồi. Lỗi hay gặp là dừng ở đây và đánh dấu hộp này. Nhưng một hộp xét mọi con chó mà chưa hộp nào đứng trước nhận. Con chó {{ between.other }} chưa được nhận, và IoU với nó là {{ between.other_iou }}. Vậy hộp {{ between.n }} nhận {{ between.other }}, và là một phát hiện đúng.

Không phải bộ đánh giá (benchmark) nào cũng làm như vậy. COCO xét tiếp các con chó khác, như bạn vừa làm. Pascal VOC, ra đời trước, thì dừng ở con chó có IoU cao nhất. Ở đó, hộp {{ between.n }} sẽ là báo nhầm. Vì vậy, trước khi so các con số của hai paper, hãy xem chúng có được tính theo cùng một quy tắc không.

## Tiếp theo

Hộp {{ near.n }} đã thành phát hiện đúng với IoU chỉ {{ near.iou }}. Nếu như thế chưa đủ tốt thì sao?
