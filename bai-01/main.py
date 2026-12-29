"""Chương trình menu dòng lệnh tra cứu kho trang sức PNJ. Chạy: python main.py"""
from kho_trang_suc import make_stock, check_code, find_item, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    items = make_stock()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                for position, (code, name) in enumerate(items):
                    print(f"{position}. {code} | {name}")
            elif choice == "2":
                code = check_code(input("Mã sản phẩm: "))
                position, steps = find_item(items, code)
                if position is None:
                    print(f"Không có {code} ({steps} lần xét)")
                else:
                    _, name = items[position]
                    print(f"Tìm thấy {code} | {name} ở vị trí {position} ({steps} lần xét)")
            elif choice == "3":
                code = input("Mã sản phẩm: ")
                name = input("Tên sản phẩm: ")
                code, position = add_item(items, code, name)
                print(f"Đã thêm {code} ở vị trí {position}")
            elif choice == "4":
                print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            # Dữ liệu sai chỉ hủy thao tác hiện tại, không dừng chương trình.
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
