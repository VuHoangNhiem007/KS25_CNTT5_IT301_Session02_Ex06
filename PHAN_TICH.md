
# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1.1 Xem toàn bộ | Lựa chọn 1 | In giao dịch và số dư sau từng giao dịch | Menu phụ sai: Lựa chọn không hợp lệ. |
| 1.2 Xem gần nhất | k là số nguyên dương | In k giao dịch gần nhất, mới nhất trước | Lỗi: Số giao dịch phải là số nguyên dương |
| 2. Ghi giao dịch | Loại THU/CHI, số tiền | Tạo mã tiếp theo, ghi giao dịch, in số dư | Loại sai, tiền sai hoặc quỹ không đủ |
| 3.1 Báo cáo tổng | Lựa chọn 1 | In tổng thu, tổng chi, số dư | Menu phụ sai |
| 3.2 Top chi | Lựa chọn 2 | In tối đa 3 khoản chi lớn nhất | Không có khoản chi: Chưa có khoản chi nào. |
| 4. Benchmark | Không nhập | In thời gian và kích thước list sổ | — |
| 5. Thoát | Lựa chọn 5 | In số dư chốt ca và lời chào | — |

Số tiền phải là số nguyên dương.
Loại giao dịch chỉ được là THU hoặc CHI, không phân biệt chữ hoa chữ thường.

Nếu khoản CHI lớn hơn số dư, giao dịch bị từ chối và sổ giữ nguyên.
Nếu khoản CHI bằng số dư, giao dịch được ghi và số dư về 0.

Menu phụ sai in "Lựa chọn không hợp lệ.".
Menu chính sai in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.".

## 2. Luồng chương trình

1. Tạo sổ mẫu bằng make_book().
2. Hiển thị menu chính.
3. Nhập lựa chọn:
   - 1: xem toàn bộ sổ hoặc các giao dịch gần nhất.
   - 2: nhập loại và số tiền, kiểm tra rồi ghi giao dịch.
   - 3: xem báo cáo tổng hoặc top khoản chi.
   - 4: đo hiệu năng với các kích thước sổ.
   - 5: in số dư chốt ca và kết thúc.
4. Nếu dữ liệu nhập sai, in thông báo lỗi và tiếp tục.
5. Sau khi thực hiện chức năng, quay lại menu chính.

## 3. Hai cách tính số dư từng dòng

### Cộng lại từ đầu cho mỗi dòng

Với mỗi giao dịch thứ i, chương trình cộng hoặc trừ tất cả giao dịch từ đầu sổ đến giao dịch i.

Số lần cập nhật số dư theo n giao dịch:

1 + 2 + 3 + ... + n
= n(n + 1) / 2

Độ phức tạp thời gian là O(n²).

Với 40.000 giao dịch:
40.000 × 40.001 / 2 = 800.020.000 lượt cập nhật số dư.

Cách này rất chậm khi sổ dài.

### Một lượt duyệt

Chương trình bắt đầu từ OPENING, lần lượt cộng THU hoặc trừ CHI rồi lưu số dư sau từng giao dịch.

Số lượt cập nhật số dư là n.
Độ phức tạp thời gian là O(n).

Với 40.000 giao dịch chỉ cần 40.000 lượt cập nhật số dư, nhanh hơn rất nhiều so với cách O(n²).

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: điền theo máy đang chạy.

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---:|---:|
| 20.000 | | |
| 40.000 | | |
| 80.000 | | |

Nhận xét:

Khi n tăng gấp đôi, thời gian tính số dư của cách một lượt duyệt thường tăng xấp xỉ 2 lần.
Kích thước list sổ cũng tăng gần tuyến tính theo số phần tử, nhưng có thể không đúng chính xác 2 lần do cách Python cấp phát bộ nhớ.

sys.getsizeof(book) chỉ đo kích thước của list ngoài, bao gồm vùng chứa các tham chiếu.
Nó không tính đầy đủ kích thước các list giao dịch con, chuỗi mã, chuỗi loại giao dịch và các số tiền bên trong.

Do đó đây là kích thước nông (shallow size), không phải tổng bộ nhớ của toàn bộ sổ.

## 5. Top khoản chi

Chương trình lọc các giao dịch CHI vào list riêng rồi sắp xếp giảm dần theo số tiền.

Sắp xếp ổn định giúp các khoản chi bằng nhau giữ thứ tự xuất hiện trong sổ.
Danh sách sổ gốc không bị thay đổi.

Độ phức tạp lọc là O(n), sắp xếp là O(n log n).
