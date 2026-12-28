Huấn luyện là thay đổi các trọng số (weight) của một mô hình, từng bước một, để nó sai ít đi. Một con số cho biết nó đang sai nhiều đến đâu: **mất mát (loss)**.

Giả sử một mô hình chỉ có hai trọng số, $w_1$ và $w_2$. Khi đó bạn vẽ được một tấm bản đồ của mất mát:

![Bản đồ của mất mát. Mỗi điểm là một cặp trọng số. Dấu chéo đánh dấu cặp có mất mát nhỏ nhất. S là chỗ mà việc huấn luyện đang đứng.](figure:the_map)

Hãy đọc nó như bản đồ một vùng núi, với mất mát thay cho độ cao. Mọi điểm trên cùng một đường có mất mát bằng nhau, và con số ghi trên đường cho biết mất mát đó là bao nhiêu. Một đường như vậy gọi là **đường mức (level line)**. Một số đường không ghi số, để bản đồ dễ đọc.

Bạn nhìn bản đồ từ trên cao, nên thấy ngay điểm thấp nhất. Việc huấn luyện thì không thấy bản đồ. Nó chỉ biết mất mát dốc đến đâu quanh điểm nó đang đứng, theo từng hướng, như một người xuống núi trong sương mù dày đặc. Chỉ từ đó, nó chọn một bước. Rồi nó lại dò mặt đất dưới chân, và đi bước tiếp theo.

Mục tiêu của bài này là nhìn thấy, trên bản đồ của mất mát, bước huấn luyện tiếp theo đưa hai trọng số đến đâu, và vì sao việc huấn luyện thường không đi thẳng tới điểm thấp nhất.

Một mạng thật có hàng triệu trọng số, và không ai vẽ nổi bản đồ mất mát của nó. Nhưng những gì bạn thấy ở đây với hai trọng số cũng xảy ra ở đó.

Bạn cần biết gradient, mũi tên ghép từ các độ dốc (slope) theo từng trọng số, như trong *The Smallest Push*, và [các quy tắc đạo hàm (differentiation rules)](concept:differentiation-rules).

Bạn trả lời ngay trên bản đồ: bạn xoay các mũi tên và kéo các điểm. Phần lớn chỉ cần ước lượng bằng mắt, và trang nào cũng nói rõ gần đến đâu là đủ. Mỗi lượt làm bài nhận những bản đồ khác.

Trên mọi trang, **xuống** nghĩa là tới chỗ có mất mát nhỏ hơn, và **lên** là tới chỗ có mất mát lớn hơn, không bao giờ là về phía cuối trang hay đầu trang. Mỗi ô của lưới rộng 1 và cao 1.
