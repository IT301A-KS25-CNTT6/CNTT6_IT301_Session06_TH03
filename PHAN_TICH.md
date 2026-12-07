# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `make_orders()` | Không có | Bản sao danh sách 9 đơn mẫu; mỗi đơn được copy nên sửa bản sao không ảnh hưởng `SAMPLE` | — |
| `money(amount)` | `amount`: số nguyên ≥ 0 | Chuỗi tiền có dấu chấm ngăn hàng nghìn, ví dụ `120.000đ` | — |
| `normalize_code(code)` | `code`: chuỗi dạng `PC` + đúng 4 chữ số (bỏ khoảng trắng hai đầu, không phân biệt hoa/thường) | Mã đã chuẩn hoá, ví dụ `" pc1007 "` → `"PC1007"` | `ValueError("Mã đơn phải có dạng PC và 4 chữ số")` |
| `add_order(orders, code, amount_text)` | `code`: chuỗi; `amount_text`: chuỗi chữ số hoặc số nguyên | Thêm `[MÃ, "MOI", tiền]` vào cuối list và trả về đơn mới | `"Mã đơn phải có dạng PC và 4 chữ số"`; `"Số tiền phải là số nguyên dương"` (rỗng, chứa ký tự lạ, `bool`, ≤ 0) |
| `cancel_order(orders, code)` | `code`: chuỗi mã đơn | Đổi mọi đơn cùng mã đang `MOI` thành `HUY`; trả về số đơn vừa hủy | `"Không có đơn <MÃ> đang chờ"`; `"Mã đơn phải có dạng PC và 4 chữ số"` |
| `compact(orders)` | `orders`: list đơn (mỗi đơn `[MÃ, TRẠNG_THÁI, TIỀN]`) | Sửa tại chỗ: dồn các đơn `MOI` về đầu, giữ nguyên độ dài; trả `(số đơn MOI, số lần gán)` | — |
| `drop_cancelled(orders)` | `orders`: list đơn | Dồn các đơn không `HUY` về đầu rồi cắt đuôi một lần; trả về số đơn đã bỏ | — |
| `merge_duplicates(orders)` | `orders`: list đơn | Giữ đơn đầu tiên của mỗi nhóm mã trùng **liền nhau**, cắt đuôi một lần; trả về số đơn đã gộp | — |
| `reverse_in_place(orders)` | `orders`: list đơn | Đảo thứ tự tại chỗ bằng hai chỉ số; list rỗng/1 phần tử không đổi | — |
| Menu 1 – Xem danh sách (`show_orders`) | Không có | Mỗi dòng `STT. MÃ \| TRẠNG_THÁI \| TIỀN`, ví dụ `1. PC1001 \| MOI \| 120.000đ` | Danh sách rỗng in `"Danh sách đơn trống."` |
| Menu 2 – Nhận đơn | Mã đơn; số tiền | In `"Đã nhận đơn <MÃ>."` | In `"Lỗi: <thông báo>"` theo `add_order` |
| Menu 3 – Hủy đơn | Mã đơn | In `"Đã hủy <k> đơn."` | In `"Lỗi: Không có đơn <MÃ> đang chờ"` hoặc `"Lỗi: Mã đơn phải có dạng PC và 4 chữ số"` |
| Menu 4 – Dọn danh sách | Lựa chọn phụ `1`/`2`/`3` | `1` → `"Đã bỏ <k> đơn hủy. Còn <n> đơn."`; `2` → `"Đã gộp <k> đơn trùng. Còn <n> đơn."`; `3` → `"Đã đảo thứ tự danh sách."` | Lựa chọn phụ khác: `"Lựa chọn không hợp lệ."` |
| Menu 5 – Thoát | Lựa chọn `5` | In `"Đã chốt danh sách đơn. Tạm biệt!"` rồi kết thúc | Lựa chọn chính khác 1–5: `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` |

## 2. Luồng chương trình

1. `main()` gọi `make_orders()` để tạo bản sao danh sách 9 đơn mẫu.
2. Lặp vô hạn: `show_menu()` in menu 1–5, đọc lựa chọn đã `strip()`.
3. Rẽ nhánh:
   - `"1"` — `show_orders(orders)`: in danh sách hoặc thông báo trống.
   - `"2"` — đọc mã và số tiền, `try` gọi `add_order`; thành công in `"Đã nhận đơn <MÃ>."`, `ValueError` in `"Lỗi: ..."`.
   - `"3"` — đọc mã, `try` gọi `cancel_order`; thành công in `"Đã hủy <k> đơn."`, `ValueError` in `"Lỗi: ..."`.
   - `"4"` — gọi `cleanup_menu(orders)` với menu phụ:
     - `"1"` → `drop_cancelled`, in `"Đã bỏ <k> đơn hủy. Còn <n> đơn."`;
     - `"2"` → `merge_duplicates`, in `"Đã gộp <k> đơn trùng. Còn <n> đơn."`;
     - `"3"` → `reverse_in_place`, in `"Đã đảo thứ tự danh sách."`;
     - khác → `"Lựa chọn không hợp lệ."`.
   - `"5"` — in `"Đã chốt danh sách đơn. Tạm biệt!"` rồi `break`.
   - khác — in `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."`.
4. Sau mỗi thao tác quay lại bước 2; mọi thao tác dọn sửa trực tiếp cùng một list `orders`.

## 3. Chạy tay compact

Danh sách ban đầu (chỉ số 0-based): `0 PC1001 MOI`, `1 PC1002 HUY`, `2 PC1003 MOI`, `3 PC1003 MOI`, `4 PC1004 HUY`, `5 PC1005 MOI`, `6 PC1005 MOI`, `7 PC1005 MOI`, `8 PC1006 MOI`.

`compact` duyệt `read` từ 0 đến 8; khi gặp `MOI` thì hoán đổi nó với vị trí `write` (nếu khác nhau) rồi tăng `write`. Mỗi lần hoán đổi tốn đúng 2 phép gán vào list; nếu `write == read` thì không gán. Cột **chỉ số ghi** là `write` sau khi xử lý bước đó; cột **số lần gán** là cộng dồn.

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 2 | 2 | PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 2 |
| 3 | 3 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 4 |
| 4 | 3 | PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006 | 4 |
| 5 | 4 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006 | 6 |
| 6 | 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006 | 8 |
| 7 | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006 | 10 |
| 8 | 7 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004 | 12 |

Kết quả: `write = 7` (7 đơn `MOI` ở đầu, 2 đơn `HUY` ở cuối), tổng **12 lần gán** (6 lần hoán đổi × 2). Thứ tự 7 đơn `MOI` được giữ nguyên; hai đơn `HUY` không cần bảo toàn thứ tự. Với list rỗng, vòng lặp không chạy nên trả `(0, 0)`.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần `remove` phải tìm phần tử rồi dịch toàn bộ phần tử phía sau lên một vị trí. Xóa `M` phần tử khỏi `N` phần tử có thể tốn tới `(N-1) + (N-2) + … ≈ N(N-1)/2` lượt dịch, tức bậc `N²` | `O(N²)` trường hợp xấu (chính xác hơn `O(M·N)` với `M` phần tử bị xóa) |
| Dồn tại chỗ | Duyệt `read_idx` đúng một lượt; mỗi đơn cần giữ được ghi tối đa một lần vào `write_idx`, đơn bị bỏ không gây dịch; cuối cùng `del orders[write_idx:]` một lần | `O(N)` thời gian, `O(1)` bộ nhớ phụ |
