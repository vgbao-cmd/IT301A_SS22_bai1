# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho | Lựa chọn `1` (chuỗi) | Mỗi cặp tạo một dòng như `0. PNJ1003 \| Nhẫn vàng 18K`. Chỉ số bắt đầu từ 0, theo thứ tự mã hiện tại. | Kho rỗng không in dòng sản phẩm. Xem kho không thay đổi danh sách. |
| 2. Tra mã | Lựa chọn `2`, mã sản phẩm (chuỗi) | Ví dụ `Tìm thấy PNJ1003 \| Nhẫn vàng 18K ở vị trí 0 (3 lần xét)`. Mã được bỏ khoảng trắng hai đầu và viết hoa. | Mã sai dạng: `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`. Mã đúng dạng nhưng không có: `Không có <mã> (<k> lần xét)`, kể cả khi nằm ngoài hai đầu kho; kho rỗng có 0 lần xét. Hai mã đầu và cuối của kho mẫu đều tìm thấy sau 3 lần. Kho 9.000 mã cần tối đa 14 lần xét mỗi lượt. |
| 3. Thêm sản phẩm | Lựa chọn `3`, mã và tên (chuỗi) | `Đã thêm <mã> ở vị trí <i>`. Tên được bỏ khoảng trắng hai đầu; chèn vào đầu, giữa hoặc cuối tùy mã. | Kho rỗng chèn ở vị trí `0`. Mã sai dạng báo như khi tra; mã trùng báo `Lỗi: Mã sản phẩm đã có: <mã>`; tên rỗng hoặc dài hơn 30 ký tự sau khi cắt khoảng trắng báo `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự`. Không thêm gì khi có lỗi. |
| 4. Thoát | Lựa chọn `4` (chuỗi) | `Kho có <n> sản phẩm. Tạm biệt!` rồi kết thúc. | Kho rỗng in số lượng `0`; thao tác thêm thất bại không làm tăng số lượng. |
| Lựa chọn khác | Ví dụ `9`, chữ hoặc chuỗi rỗng | Không thực hiện thao tác. | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi quay lại menu. |

## 2. Luồng chương trình

1. Gọi `make_stock()` một lần. Danh sách lưu các tuple `(mã, tên)` theo mã tăng dần. Vì mọi mã có cùng tiền tố `PNJ` và đúng bốn chữ số ASCII, thứ tự chuỗi khớp với thứ tự phần số.
2. In menu và đọc lựa chọn. Chọn `1` thì duyệt kho theo thứ tự hiện tại và in chỉ số cùng dữ liệu sản phẩm.
3. Chọn `2` thì đọc và kiểm tra mã qua `check_code()`, rồi dùng `find_item()` để lấy vị trí hoặc `None` cùng số lần xét. Kiểm tra `position is None` để không nhầm vị trí `0` với không tìm thấy.
4. Chọn `3` thì đọc mã và tên. `insert_position()` tìm vị trí đầu tiên có mã lớn hơn hoặc bằng mã mới: nếu mã giữa nhỏ hơn mã mới, tìm về bên phải; ngược lại, tìm về bên trái vì vị trí đáp án có thể nằm tại hoặc trước `mid`. Khi hết đoạn, `lo` là vị trí chèn, có thể bằng `len(items)`. Kiểm tra trùng tại vị trí này và kiểm tra tên trước khi chèn, không cần xếp lại kho.
5. Chọn `4` thì in số sản phẩm và thoát. CLI bắt `ValueError`, thêm tiền tố `Lỗi: ` và in lại menu. Các hàm nghiệp vụ không đọc bàn phím hoặc in thông báo.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

- **B1:** Chuẩn hóa và xác thực mã. Khởi tạo `lo = 0`, `hi = len(items) - 1`, `steps = 0`.
- **B2:** Nếu `lo > hi`, trả `(None, steps)`. Nếu không, tính `mid = (lo + hi) // 2`, lấy `items[mid][0]` và tăng `steps` đúng một lần cho lượt xét này.
- **B3:** Nếu mã cần tìm bằng mã giữa, trả `(mid, steps)`.
- **B4:** Nếu mã cần tìm nhỏ hơn mã giữa, bỏ `mid` và phần bên phải bằng `hi = mid - 1`. Nếu lớn hơn, bỏ `mid` và phần bên trái bằng `lo = mid + 1`. Quay lại B2.

```mermaid
flowchart TD
    A([Nhận mã cần tra]) --> B[Chuẩn hóa và kiểm tra mã]
    B --> C["Đặt lo = 0, hi = n - 1, steps = 0"]
    C --> D{"lo <= hi?"}
    D -->|Không| E([Trả None và steps])
    D -->|Có| F["Tính mid, lấy mã giữa, tăng steps"]
    F --> G{Mã cần tìm bằng mã giữa?}
    G -->|Có| H([Trả mid và steps])
    G -->|Không| I{Mã cần tìm nhỏ hơn mã giữa?}
    I -->|Có| J["Đặt hi = mid - 1"]
    I -->|Không| K["Đặt lo = mid + 1"]
    J --> D
    K --> D
```

| Mã cần tìm | Lượt | `lo` | `hi` | `mid` | Mã giữa | Kết quả |
|---|---:|---:|---:|---:|---|---|
| `PNJ1003` | 1 | 0 | 6 | 3 | `PNJ1017` | Nhỏ hơn, đặt `hi = 2`. |
| `PNJ1003` | 2 | 0 | 2 | 1 | `PNJ1008` | Nhỏ hơn, đặt `hi = 0`. |
| `PNJ1003` | 3 | 0 | 0 | 0 | `PNJ1003` | Bằng, trả `(0, 3)`. |
| `PNJ1030` | 1 | 0 | 6 | 3 | `PNJ1017` | Lớn hơn, đặt `lo = 4`. |
| `PNJ1030` | 2 | 4 | 6 | 5 | `PNJ1026` | Lớn hơn, đặt `lo = 6`. |
| `PNJ1030` | 3 | 6 | 6 | 6 | `PNJ1030` | Bằng, trả `(6, 3)`. |
| `PNJ1020` | 1 | 0 | 6 | 3 | `PNJ1017` | Lớn hơn, đặt `lo = 4`. |
| `PNJ1020` | 2 | 4 | 6 | 5 | `PNJ1026` | Nhỏ hơn, đặt `hi = 4`. |
| `PNJ1020` | 3 | 4 | 4 | 4 | `PNJ1021` | Nhỏ hơn, đặt `hi = 3`; đoạn rỗng, trả `(None, 3)`. |

## 4. Vì sao `lo <= hi`; vì sao vòng lặp dừng

Đoạn `[lo, hi]` chứa cả hai đầu. Khi `lo == hi` vẫn còn đúng một mã chưa xét. Với `PNJ1003`, sau hai lượt đoạn còn `[0, 0]`; `while lo < hi` sẽ dừng và báo sai là không có, còn `while lo <= hi` xét nốt ô `0` và tìm thấy.

Nếu chưa tìm thấy ở `mid`, danh sách tăng dần cho phép loại cả `mid` và nửa chắc chắn không chứa mã cần tìm. `hi = mid - 1` hoặc `lo = mid + 1` làm đoạn nhỏ đi sau mỗi lượt. Vòng lặp kết thúc khi tìm thấy hoặc khi `lo > hi`. Kho rỗng khởi tạo `lo = 0`, `hi = -1`, nên không đọc phần tử nào và đếm `0` lượt.

## 5. Số lần xét nhiều nhất và Big-O

Với `n > 0`, sau một lần xét không khớp, đoạn còn lại có tối đa `floor(n / 2)` phần tử. Số lần xét tối đa là `floor(log₂(n)) + 1`: với `7` mã là `3`, với `9.000` mã là `14`. Với `n = 0`, số lần xét là `0`.

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Tra mã | `O(log n)` với `n >= 2` (so mã có độ dài cố định); tốt nhất `O(1)` nếu trúng ngay giữa. | `O(1)` |
| Tìm vị trí chèn và kiểm tra trùng | Tìm nhị phân `O(log n)`, kiểm tra đúng một vị trí `O(1)` sau đó. | `O(1)` |
| Chèn vào list Python | `O(n)` xấu nhất vì có thể phải dời các phần tử bên phải, hoặc cấp phát lại list. Chèn cuối là `O(1)` khấu hao. | Không tạo list thứ hai trong thuật toán; việc mở rộng list do Python quản lý. |

Tổng thời gian thêm sản phẩm là `O(n)` trong trường hợp xấu nhất, dù đã tìm được vị trí trong `O(log n)`. Tra cứu không sửa danh sách và không cần duyệt tuần tự.
