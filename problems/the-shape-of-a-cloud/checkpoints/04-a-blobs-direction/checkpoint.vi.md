---
title: Hướng của một đốm
label_dir: "Trục dài của đốm của bạn: bất kỳ vectơ nào dọc theo hướng mà các điểm ảnh của đốm có phương sai lớn nhất, $x$ ở ô trên và $y$ (hướng xuống) ở ô dưới"
label_ratio: "Phương sai lớn nhất của các điểm ảnh của đốm của bạn dọc theo một hướng, chia cho phương sai nhỏ nhất"
---
Một máy ảnh nhìn xuống một chi tiết máy trên băng chuyền, và một robot phải nhặt chi tiết đó lên. Một ngưỡng (threshold) đã đánh dấu các điểm ảnh thuộc về chi tiết. Gộp lại, chúng là một **đốm (blob)**. Để kẹp được chi tiết, robot phải biết nó nằm theo hướng nào.

Các điểm ảnh của đốm cũng là một đám điểm. Điểm ảnh ở cột $x$ và hàng $y$ là điểm $(x, y)$. Cột và hàng được đếm từ 0, và hàng được đếm từ trên xuống dưới.

![Đốm của bạn: {{ bn }} điểm ảnh của một bức ảnh. Các số dọc theo cạnh dưới là cột $x$, và các số ở bên trái là hàng $y$.](figure:blob)

Hai điều cho biết đốm nằm thế nào:

- **trục dài** của nó: hướng mà dọc theo đó các điểm ảnh của nó có phương sai (variance) lớn nhất;
- nó dài và mảnh đến đâu: phương sai lớn nhất dọc theo một hướng, chia cho phương sai nhỏ nhất. Đốm tròn có tỉ số 1.

## Nhiệm vụ

1. Tìm trục dài của đốm của bạn.
2. Tìm tỉ số giữa phương sai lớn nhất và phương sai nhỏ nhất của nó.

## Cần nộp

- Trục dài: vectơ nào nằm dọc theo nó cũng được, độ dài nào và dấu nào cũng được chấp nhận. $x$ ở ô trên và $y$ ở ô dưới, với $y$ tính theo chiều đi xuống.
- Tỉ số: một số. Gõ phân số như `7/3`.

<!-- hints -->
Ra phân số? Hai đáp án của bạn có nhất thiết cần chính $C$ không?

<!-- hint -->
Gấp đôi $C$: cái gì đổi, cái gì giữ nguyên?
<!-- /hints -->
