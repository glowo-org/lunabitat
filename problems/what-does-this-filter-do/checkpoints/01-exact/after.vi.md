## Một điểm ảnh trên nền đen

![Ảnh toàn màu đen, trừ một điểm ảnh. Mỗi chữ cái thay cho một trọng số. Trong phản hồi, $a$ (cam) nằm ở góc dưới bên phải.](figure:pixel_and_reply)

Hãy gửi một ảnh toàn màu đen, trừ một điểm ảnh, và cho điểm ảnh này giá trị 1. Khi đó, trong chín tích của mỗi tổng có nhiều nhất một tích khác 0. Vậy mỗi điểm ảnh trong chín điểm ảnh ở giữa phản hồi cho thấy đúng một trọng số (weight), không lẫn với trọng số nào khác.

Nhưng hãy nhìn xem các trọng số hiện ra ở đâu. Lấy điểm ảnh của phản hồi nằm ngay bên trái điểm chính giữa. Nhìn từ đó, điểm ảnh có giá trị 1 là điểm lân cận bên phải, nên bạn thấy trọng số bên phải, $f$. Hướng nào cũng vậy: các trọng số hiện ra, nhưng đã **quay nửa vòng**. Hãy quay chúng trở lại, và bạn có bộ lọc (filter):

```python
def solve(act):
    picture = np.zeros((3, 3))
    picture[1, 1] = 1
    return act(picture)[::-1, ::-1]
```

Ở đây chỉ cần một ảnh 3×3 điểm ảnh: quanh chín điểm ảnh này, phản hồi chỉ có thêm các số 0.

Lỗi hay gặp là trả về phản hồi y như lúc nhận được. Nếu bạn chỉ thử code với những bộ lọc quay nửa vòng mà vẫn như cũ, như nhiều bộ lọc làm mờ (blur), thì bạn không bao giờ nhận ra lỗi này.

## Vì sao một điểm ảnh là đủ

Bộ lọc xử lý mọi vị trí như nhau. Cũng điểm ảnh ấy mà đặt ở chỗ khác thì cho đúng chín con số ấy ở chỗ đó, và một điểm ảnh có giá trị 200 thì cho 200 lần các con số này. Ảnh nào cũng là nhiều điểm ảnh đơn lẻ cộng lại, và phản hồi của nó là tất cả các phản hồi của chúng cộng lại.

Vậy chỉ một phản hồi này cho bạn biết bộ lọc làm gì với mọi ảnh. Nó được gọi là **đáp ứng xung (impulse response)** của bộ lọc. Người ta cũng đo độ mờ của một kính thiên văn theo cách này: từ ảnh của một ngôi sao, tức là một điểm sáng duy nhất.

## Tiếp theo

Nút trong ứng dụng còn làm thêm một việc trước khi trả về phản hồi. Khi đó, một điểm ảnh trên nền đen không còn cho bạn thấy đủ các trọng số nữa.
