## Một trăm nhãn làm cả phép khớp dời đi

Bạn không cần một công thức tốt hơn. Công thức của dự án là đúng, chỉ có con số $c$ của nó sai. Chương trình có $c = 2144$. Khi không có 100 nhãn không khớp, con số này là $c = 1517$:

![Các sai số (error) trên 400 hộp mới: khoảng cách thật trừ đi dự đoán (prediction). Bên trái, người nào cũng ở gần hơn chương trình nói.](figure:before_and_after)

Vậy 2144 từ đâu ra? Hãy nhìn các sai số của chương trình trên các nhãn:

![Các sai số của chương trình trên 600 nhãn: nhãn trừ đi khoảng cách mà mô hình cho ra. Xanh dương: 500 sai số, tất cả đều nhỏ hơn 0. Cam: 100 sai số còn lại, tất cả đều lớn hơn 0.](figure:errors)

100 nhãn có sai số lớn hơn 0 đều quá lớn so với hộp của chúng, nhiều nhãn quá tới hơn 20 m. Bình phương tối thiểu (least squares) cộng **bình phương** của các sai số, nên một sai số 30 m nặng gấp 900 lần một sai số 1 m. Một sai số giảm từ 30 m xuống 29 m làm tổng nhỏ đi 59. Một sai số tăng từ 1 m lên 2 m chỉ làm tổng lớn thêm 3. Vì vậy phép khớp dời lên, về phía 100 nhãn này và ra xa 500 nhãn kia. Nó dừng ở giữa, và ở đó nó sai với tất cả mọi người.

## Khi không có bình phương

Tổng mà một phép khớp làm cho nhỏ nhất có thể gọi là **hàm mất mát (loss)** của nó. Dự án dùng **mất mát bình phương (squared loss)**. **Mất mát tuyệt đối (absolute loss)** cộng độ lớn của các sai số, không bình phương chúng.

Hãy bắt đầu từ phép khớp của chương trình, và làm cho mọi khoảng cách của nó nhỏ đi một chút. 500 sai số nhỏ đi và 100 sai số lớn lên, và trung bình mỗi sai số thay đổi một lượng gần như nhau, nên tổng giảm. Ở đây, một sai số lớn đến đâu không quan trọng, chỉ quan trọng nó nằm ở phía nào. Vì vậy phép khớp dời xuống cho đến khi nằm giữa 500 nhãn kia: $c = 1545$, và dự đoán của nó lệch 0.51 m. Như vậy cũng đạt.

Vậy mất mát tuyệt đối bảo vệ phép khớp khỏi một số nhãn sai. Nhưng nó không cho bạn biết rằng có những nhãn đó, cũng không cho biết vì sao chúng sai.

## Bỏ đi những sai số lớn nhất

Bạn cũng có thể bỏ đi những nhãn có sai số lớn nhất rồi khớp lại. Nhưng bỏ bao nhiêu? Bỏ một phần mười số nhãn, dự đoán lệch 0.80 m. Bỏ một phần sáu, dự đoán lệch 0.50 m. Vậy bạn phải biết trước rằng có nhiều nhãn sai đến thế.

Độ lớn của sai số cũng không cho biết đó là những nhãn nào, vì các nhãn sai đã kéo lên chính phép khớp mà bạn lấy làm mốc để đo. Ở đây, một nhãn sai có thể chỉ lệch 6 m, còn một nhãn tốt lại lệch 16 m.

## Tiếp theo

Bây giờ mô hình đã đúng. Nhưng trong tệp vẫn còn 100 nhãn không khớp với nó.
