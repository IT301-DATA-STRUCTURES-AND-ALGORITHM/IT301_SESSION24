"""Chương trình menu dòng lệnh ghép sách theo phiếu quà tặng Fahasa."""
from phieu_qua import make_books, money, check_amount, find_pair, find_many, add_book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA - DÙNG HẾT PHIẾU QUÀ TẶNG =====")
    print("1. Xem sách")
    print("2. Tìm hai cuốn cho một phiếu")
    print("3. Tìm cho nhiều phiếu")
    print("4. Thêm sách")
    print("5. Thoát")


def show_pair(voucher, pair):
    """Có sẵn. In kết quả cho một phiếu."""
    if pair is None:
        print("Phiếu %s: không có hai cuốn nào vừa đúng" % money(voucher))
    else:
        print("Phiếu %s: %s %s + %s %s" % (money(voucher), pair[0][0], pair[0][1], pair[1][0], pair[1][1]))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    books = make_books()
    codes = set()

    for book in books:
        codes.add(book[0])

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        try:
            match choice:
                case "1":
                    count = 0
                    for i in range(len(books)):
                        print(f"{i+1}. {books[i][0]} | {books[i][1]} | {money(books[i][2])}")
                        count = count + 1
                    print(f"Có {count} cuốn")

                case "2":
                    voucher = check_amount(input("Giá trị phiếu: "))
                    pair = find_pair(books, voucher)
                    show_pair(voucher, pair)

                case "3":
                    text = input("Nhập các phiếu: ")
                    result = find_many(books, text)

                    for voucher, pair in result:
                        show_pair(voucher, pair)

                case "4":
                    code = input("Nhập mã sách: ")
                    name = input("Nhập tên sách: ")
                    price = input("Nhập giá sách: ")

                    book = add_book(books, codes, code, name, price)
                    print(f"Đã thêm {book[0]} | {book[1]} | {money(book[2])}")

                case "5":
                    print(f"Kho có {len(books)} cuốn. Tạm biệt!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()