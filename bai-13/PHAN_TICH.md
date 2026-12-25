# Đề xuất và phân tích giải pháp: số cặp chuyến vượt nhau

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `count_overtakes_v1` | `arrivals`: list chuỗi `"HH:MM"` theo thứ tự xuất bến | `int` số cặp (i, j) với i nhỏ hơn j mà `arrivals[i]` lớn hơn `arrivals[j]`, ví dụ sáu chuyến kịch bản trả 6 | list rỗng và list một chuyến trả 0 (bẫy 3); hai chuyến cùng giờ không bị tính vì phép so sánh là lớn hơn hẳn, nên `["11:40", "12:05", "12:05", "13:00"]` trả 0 (bẫy 1); vòng lặp chỉ đọc nên `arrivals` giữ nguyên (bẫy 4) |
| `count_overtakes_v2` | như trên | cùng `int` với `count_overtakes_v1` trên mỗi đầu vào | như trên, kể cả 0 với list rỗng và list một chuyến; đệ quy dừng ở độ dài 1 nên list rỗng vẫn trả `(0)` chứ không tràn đệ quy |
| `overtake_report` | như trên | `"Số cặp chuyến vượt nhau: 6 trên 15 cặp"`, trong đó 15 = n(n − 1)/2 với n = 6 | `[]` trả `"Không có chuyến"`; list một chuyến (hoặc nhiều chuyến nhưng không cặp nào vượt nhau) trả `"Không có cặp chuyến nào vượt nhau"` — thứ tự kiểm tra là rỗng trước, rồi mới đến số cặp bằng 0; 20.000 chuyến phải xong trong 2 giây nên hàm này dùng giải pháp 2 (bẫy 5) |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

Ý tưởng: đúng theo định nghĩa, duyệt mọi cặp chuyến (i, j) với i xuất bến trước j và đếm những cặp có giờ đến của i muộn hơn của j. Không cần sắp xếp hay thêm cấu trúc dữ liệu nào, chỉ cần hai vòng lặp lồng nhau. Vì mỗi cặp được xét đúng một lần nên số phép so sánh luôn là n(n − 1)/2, không phụ thuộc dữ liệu.

Minh họa trên sáu chuyến kịch bản (chỉ số đếm từ 1), các cặp được đếm:

```text
(2,3) 12:05 > 11:55      (2,6) 12:05 > 11:50      (3,6) 11:55 > 11:50
(4,5) 12:30 > 12:05      (4,6) 12:30 > 11:50      (5,6) 12:05 > 11:50
tong: 6 cap vuot nhau, 15 phep so sanh
```

Giải thuật từng bước:

- B1: đặt bộ đếm `dem = 0`, gọi n là số chuyến.
- B2: với i chạy từ 0 đến n − 2 (chuyến xuất bến trước).
- B3: với j chạy từ i + 1 đến n − 1 (chuyến xuất bến sau).
- B4: nếu `arrivals[i] > arrivals[j]` thì `dem += 1`; so chuỗi `"HH:MM"` trực tiếp được vì định dạng luôn hai chữ số nên thứ tự từ điển đúng như thứ tự giờ.
- B5: trả `dem`. Danh sách đầu vào chỉ được đọc nên không bị sửa.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

Ý tưởng: số cặp vượt nhau chính là số nghịch thế của danh sách giờ đến. Chia đôi danh sách, đếm đệ quy trong từng nửa, rồi khi trộn hai nửa đã xếp tăng, mỗi lần lấy một phần tử bên phải thì mọi phần tử còn lại của bên trái đều lớn hơn nó — tức nó vượt đúng `len(trai) - i` chuyến xuất bến sớm hơn. Cộng ba phần lại. Cách làm này dùng chính Merge sort đã học ở bài 09, chỉ thêm một phép cộng trong lúc trộn.

Minh họa: xem mục 7 (cây chia và số cặp tìm được ở mỗi lần trộn), tổng 1 + 0 + 1 + 2 + 2 = 6 cặp bằng giải pháp 1.

Giải thuật từng bước của `dem_de_quy(arrivals)`:

- B1: nếu độ dài nhỏ hơn 2 thì trả `(list(arrivals), 0)` — một chuyến không tạo được cặp nào.
- B2: chia đôi tại `giua`, gọi đệ quy nhận `(trai, cap_trai)` và `(phai, cap_phai)`; hai list này đã xếp tăng theo giờ đến.
- B3: trộn bằng `tron_dem`: so `phai[j] < trai[i]`; nếu đúng thì nạp `phai[j]` và cộng `len(trai) - i` vào bộ đếm cặp, nếu sai thì nạp `trai[i]`. Dấu `<` nghiêm ngặt nên hai chuyến cùng giờ không bị đếm (bẫy 1).
- B4: khi một bên hết, `extend` nốt phần còn lại của bên kia — phần đó không tạo thêm cặp vượt nhau nào vì mọi chỉ số của nó đã được xét.
- B5: trả `(tron, cap_trai + cap_phai + cap_tron)`; `count_overtakes_v2` lấy thành phần thứ hai. Lát cắt tạo list mới nên dữ liệu gốc không bị sửa.

## 4. Số phép so sánh và số đo

Giải pháp 1 luôn đúng n(n − 1)/2 phép. Giải pháp 2 đếm bằng biến đặt trong vòng trộn, trên cùng một dữ liệu ngẫu nhiên hạt giống 9 (`random.Random(9)`, giờ trong 00:00–23:59), mỗi hàm chạy 3 lần lấy kết quả nhanh nhất:

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499.500 | 8.710 | 35,6 | 2,03 |
| 2.000 | 1.999.000 | 19.428 | 143,4 | 4,45 |
| 4.000 | 7.998.000 | 42.851 | 573,2 | 9,64 |

Số cặp vượt nhau của ba dữ liệu trên lần lượt là 245.880, 978.713 và 3.969.985 — hai hàm cho cùng một con số, và biến đếm của giải pháp 2 tái hiện đúng các số đó nên bản đếm không lệch bản chạy thật.

Khi n gấp đôi, giải pháp 1 tốn thêm ×4,0 thời gian (đúng bậc hai), giải pháp 2 thêm ×2,2 (đúng n log n). Số phép của giải pháp 2 nhỏ hơn n log2 n một chút: 8.710 so với 9.966, 42.851 so với 47.863, tức khoảng 10 phép trên mỗi phần tử.

Ở cỡ báo cáo tháng n = 20.000: giải pháp 1 cần 199.990.000 phép và đo được **15 s**, trong khi `overtake_report` dùng giải pháp 2 chạy **0,057 s** (99.387.313 cặp trên 199.990.000 cặp) — nhanh hơn khoảng 263 lần và nằm gọn trong ngưỡng 2 giây của bẫy 5.

Phiên bản Python, máy đo: Python 3.14.10, Linux Arch 7.3.9-arch1-1 x86_64, Intel i5-13420H (12 luồng), đo lúc máy không chạy tác vụ khác.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n²), đo ×4,0 mỗi lần gấp đôi n | O(n log n), đo ×2,2 mỗi lần gấp đôi n |
| Bộ nhớ phụ (Big-O) | O(1) — chỉ một bộ đếm | O(n) — list kết quả ở mỗi lần trộn cộng lát cắt của từng tầng đệ quy |
| Kết quả đo | 573,2 ms ở n = 4.000 và 15 s ở n = 20.000 (không đạt bẫy 5) | 9,64 ms ở n = 4.000 và 0,057 s ở n = 20.000 cho cả báo cáo |
| Dễ đọc, dễ bảo trì | ngắn, dịch thẳng định nghĩa ra code, người mới đọc hiểu ngay; khó giải thích sao mà chậm | dài hơn và phải hiểu vì sao `len(trai) - i` đếm đúng số cặp; một khi đã hiểu thì rất gọn, chỉ thêm một phép cộng vào Merge sort quen thuộc |
| Phù hợp bối cảnh | hợp với kiểm tra nhanh một tuyến vài chục chuyến, hoặc để đối chiếu kết quả khi sửa giải pháp 2 | hợp với báo cáo tháng gộp mọi tuyến tới 20.000 chuyến, và khi cần mở rộng thành danh sách tuyến thì chỉ tốn thêm O(n log n) cho mỗi tuyến |

## 6. Lựa chọn và lý do

`overtake_report` dùng **giải pháp 2**. Lý do trực tiếp từ bảng số đo: ở đúng cỡ dữ liệu của báo cáo tháng (n = 20.000), giải pháp 1 mất 15 s — gấp 7,5 lần ngưỡng 2 giây mà đề ra — còn giải pháp 2 mất 0,057 s, tức cả báo cáo cho một tháng gộp mọi tuyến vẫn nhanh hơn một cú nhấn phím. Giải pháp 1 cũng không thắng ở tiêu chí nào ngoài bộ nhớ O(1) và độ đơn giản, mà bộ nhớ phụ O(n) của giải pháp 2 với 20.000 chuỗi giờ đến là không đáng kể. `count_overtakes_v1` vẫn được giữ nguyên vì đề yêu cầu hai hàm cùng kết quả và nó là cách đối chiếu rẻ nhất khi sửa phần trộn: mỗi lần đổi `tron_dem` chỉ cần chạy song song hai hàm trên dữ liệu ngẫu nhiên là thấy lỗi ngay.

## 7. Chạy tay ví dụ sáu chuyến

Giải pháp 1: đã ghi ở mục 2 — sáu cặp (2,3), (2,6), (3,6), (4,5), (4,6), (5,6), tốn 15 phép so sánh.

Giải pháp 2: cây chia và số cặp tìm được ở mỗi lần trộn (mỗi chuyến ghi bằng giờ đến):

```text
chia [11:40 12:05 11:55 12:30 12:05 11:50]
  trai [11:40 12:05 11:55]
    chia [11:40] | [12:05 11:55]
      chia [12:05] | [11:55]
      tron [12:05] + [11:55] -> [11:55 12:05]                      +1 cap  (11:55 vuot 12:05)
    tron [11:40] + [11:55 12:05] -> [11:40 11:55 12:05]             +0 cap
  phai [12:30 12:05 11:50]
    chia [12:30] | [12:05 11:50]
      chia [12:05] | [11:50]
      tron [12:05] + [11:50] -> [11:50 12:05]                      +1 cap  (11:50 vuot 12:05)
    tron [12:30] + [11:50 12:05] -> [11:50 12:05 12:30]             +2 cap  (11:50 va 12:05 deu vuot 12:30)
  tron [11:40 11:55 12:05] + [11:50 12:05 12:30]
     -> [11:40 11:50 11:55 12:05 12:05 12:30]                       +2 cap  (11:50 vuot 11:55 va 12:05)
tong: 1 + 0 + 1 + 2 + 2 = 6 cap, dung bang giai phap 1
```

Lần trộn cuối cho thấy đúng chỗ hai giải pháp gặp nhau: khi `11:50` bên phải được nạp, phần bên trái còn lại là `[11:55, 12:05]` — hai chuyến xuất bến sớm hơn nhưng đến muộn hơn, nên cộng 2. Cặp `12:05` (bên trái) và `12:05` (bên phải) không được cộng vì phép so sánh là nhỏ hơn hẳn, đó là bẫy 1. Tổng số phép so sánh giải pháp 2 cần cho sáu chuyến là 9, so với 15 của giải pháp 1.
