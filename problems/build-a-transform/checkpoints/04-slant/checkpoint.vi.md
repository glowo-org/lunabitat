---
title: Chữ nghiêng
label_S: "Ma trận $S$ của phép trượt dọc trục ${{ slant.axis }}$ làm cho {% if slant.axis == 'x' %}nét chữ từ $(0, 0)$ tới $({{ slant.tip | join(', ') }})$ đứng thẳng, với đầu mút nằm trên trục $y${% else %}đường chân chữ từ $(0, 0)$ tới $({{ slant.tip | join(', ') }})$ nằm ngang, với đầu mút nằm trên trục $x${% endif %} ($x$ hướng sang phải, $y$ {{ words.slant_y }}): điền từng phần tử như khi bạn viết tay"
label_q: "Nơi điểm $({{ slant.point | join(', ') }})$ rơi tới qua phép trượt đó: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Một **phép trượt** (shear) làm tờ giấy méo đi, như một cỗ bài bị nghiêng khi bạn đẩy lá trên cùng sang ngang. Chữ in nghiêng (italic) là chữ đứng sau một phép trượt, và chữ viết tay bị nghiêng được nắn thẳng bằng một phép trượt trước khi được nhận dạng.

{% if slant.axis == "x" -%}
Phép trượt **dọc trục $x$** để mọi điểm trên trục $x$ đứng yên. Mọi điểm khác di chuyển song song với trục đó và giữ nguyên $y$: điểm có toạ độ $y$ trượt đi một đoạn $k\,y$ theo $x$, về phía $x$ âm nếu $k\,y$ âm. Số $k$ là **hệ số trượt** (shear factor), như nhau trên cả mặt phẳng.
{%- else -%}
Phép trượt **dọc trục $y$** để mọi điểm trên trục $y$ đứng yên. Mọi điểm khác di chuyển song song với trục đó và giữ nguyên $x$: điểm có toạ độ $x$ trượt đi một đoạn $k\,x$ theo $y$, về phía $y$ âm nếu $k\,x$ âm. Số $k$ là **hệ số trượt** (shear factor), như nhau trên cả mặt phẳng.
{%- endif %}

![Một cỗ bài ba lá trên giấy kẻ ô, bị trượt dọc trục ${{ slant.axis }}$ với hệ số $k = 1$: mỗi điểm trượt đi một đoạn bằng $k$ lần khoảng cách từ nó tới trục ${{ slant.axis }}$ (mũi tên xanh lá).](figure:shear_cards)

## Phép trượt của bạn

{% if slant.frame == "paper" -%}
Một trang chữ viết tay nằm trên giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng **lên**.
{%- else -%}
Một trang chữ viết tay đã được scan. Toạ độ điểm ảnh (pixel) của nó có $x$ hướng sang phải và $y$ hướng **xuống**.
{%- endif %}

{% if slant.axis == "x" -%}
Một nét nghiêng của một chữ cái chạy từ gốc toạ độ tới điểm $T = ({{ slant.tip | join(", ") }})$. Trang giấy được trượt dọc trục $x$ sao cho nét này trở nên **thẳng đứng**: đầu mút $T$ của nó phải rơi vào trục $y$.
{%- else -%}
Các nét dọc của chữ viết đứng thẳng, nhưng đường chân chữ (baseline) thì không nằm ngang: nó đi từ gốc toạ độ tới điểm $T = ({{ slant.tip | join(", ") }})$. Trang giấy được trượt dọc trục $y$ sao cho đường chân chữ trở nên **nằm ngang**: đầu mút $T$ của nó phải rơi vào trục $x$.
{%- endif %}

![{% if slant.frame == "paper" %}Tờ giấy{% else %}Bản scan{% endif %} của bạn, với $y$ {{ words.slant_y }}: {% if slant.axis == "x" %}nét nghiêng{% else %}đường chân chữ bị dốc, có các nét dọc đứng trên nó,{% endif %} từ gốc toạ độ tới $T$, và điểm $Q$.](figure:your_stroke)

## Nhiệm vụ

1. Viết ma trận $S$ của phép trượt này: ma trận mà $Sx$ là điểm rơi của $x$, với mọi $x$.
2. Phép trượt di chuyển cả trang giấy. Điểm $Q = ({{ slant.point | join(", ") }})$ rơi vào đâu?

## Cần nộp

- $S$, từng phần tử như khi bạn viết tay.
- Điểm rơi của $Q$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

Mọi phần tử đều là số nguyên hoặc phân số.

## Ghi chú

Hãy tìm hệ số trước. $T$ phải trượt bao xa, và toạ độ nào của nó quyết định điều đó? Rồi hỏi xem $e_1$ và $e_2$ đi đâu.
