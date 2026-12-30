1. So sánh build_prefix cũ và mảng đúng

- Mảng cũ: [800, 1600, 2550, 3750, 4950, 5750, 6500], dài 7 phần tử.
- Mảng đúng: [0, 800, 1600, 2550, 3750, 4950, 5750, 6500], dài 8 phần tử.
- Khác nhau ở chỗ mảng cũ thiếu số 0 ở đầu nên toàn bộ chỉ số bị lệch trái 1 vị trí.

2. stay_total 2 đến 5 ở mảng cũ thực chất cộng những đêm nào

- prefix[5] là 5750, prefix[2] là 2550, hiệu bằng 3200.
- Thực chất đang lấy tổng 6 đêm đầu trừ tổng 3 đêm đầu, tức cộng đêm 3, đêm 4 và đêm 5: 1200 + 1200 + 800 = 3200 nghìn đồng.

3. Vì sao nhận 0 trả 7 gây IndexError, còn nhận 0 trả 1 lại ra đúng 800

- Mảng cũ chỉ dài 7 với chỉ số từ 0 đến 6, nên truy cập prefix[7] bị IndexError.
- Với nhận 0 trả 1, mã cũ tính prefix[1] - prefix[0] = 1600 - 800 = 800, thực chất là giá đêm 1 chứ không phải đêm 0. Chỉ do đêm 0 và đêm 1 cùng giá 800 nên vô tình đúng tiền.
- Nếu đêm 1 có giá 950 thì dòng đó sẽ in: Nhận 0, trả 1: 2 đêm, 950 nghìn đồng.

4. Dòng làm số đêm thừa một và các đêm khi nhận 2 trả 5

- Dòng sai là nights = checkout - checkin + 1; phải sửa thành nights = checkout - checkin vì không tính đêm trả phòng.
- Khách nhận ngày 2 trả ngày 5 ở 3 đêm: đêm 2 giá 950, đêm 3 giá 1200, đêm 4 giá 1200, tổng là 3350 nghìn đồng.

5. Chạy tay stay_total sau khi sửa

- stay_total với 5 và 6: prefix[6] - prefix[5] = 5750 - 4950 = 800 nghìn đồng.
- stay_total với 0 và 7: prefix[7] - prefix[0] = 6500 - 0 = 6500 nghìn đồng.

6. So sánh 365 đêm và 10.000 lượt báo giá

- Cộng lại từ đầu mỗi lượt ở trường hợp xấu nhất là cả năm 365 đêm: cần khoảng 364 x 10.000 = 3.640.000 phép cộng.
- Dùng mảng cộng dồn: dựng mảng 1 lần mất 365 phép cộng và 10.000 lượt chỉ mất 10.000 phép trừ, tổng là 10.365 phép toán, nhanh hơn rất nhiều.

7. Độ phức tạp và bộ nhớ phụ

- build_prefix: thời gian O của n vì duyệt qua n đêm một lượt.
- stay_total: thời gian O của 1 vì chỉ thực hiện một phép trừ.
- Bộ nhớ phụ của mảng cộng dồn: O của n vì lưu n + 1 phần tử.

8. Năm bộ dữ liệu thử và kết quả thật

1. Một đêm đầu tuần nhận 0 trả 1: mong đợi 1 đêm, 800 nghìn đồng; kết quả thật 1 đêm, 800 nghìn đồng.
2. Một đêm cuối tuần nhận 3 trả 4: mong đợi 1 đêm, 1200 nghìn đồng; kết quả thật 1 đêm, 1200 nghìn đồng.
3. Cả tuần nhận 0 trả 7: mong đợi 7 đêm, 6500 nghìn đồng; kết quả thật 7 đêm, 6500 nghìn đồng.
4. Đêm cuối cùng nhận 6 trả 7: mong đợi 1 đêm, 750 nghìn đồng; kết quả thật 1 đêm, 750 nghìn đồng.
5. Hai đêm khác giá nhận 1 trả 3: mong đợi 2 đêm, 800 + 950 = 1750 nghìn đồng; kết quả thật 2 đêm, 1750 nghìn đồng.
