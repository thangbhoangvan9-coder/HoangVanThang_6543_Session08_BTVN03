# 1. Phân tích Input / Output
# Input: Tên shop, Tên sản phẩm, Mô tả sản phẩm, Danh mục sản phẩm
# Output: Thông tin sản phẩm sau chuẩn hóa, Báo cáo thống kê mô tả, số lượng từ khóa, Tên shop chuẩn hóa

# 2. Đề xuất giải pháp
# Phương thức/Hàm sử dụng: strip(), title(), lower()/upper(), split(",")
# 3. Mô tả luồng chương trình
# 1. Khởi động chương trình → Hiển thị menu chức năng.
# 2. Người dùng nhập lựa chọn menu (1–5)
# 3. Kiểm tra dữ liệu lỗi
# 4. Sau khi xử lý xong chức năng  Quay lại menu chính và tiếp tục chương trình đến khi chọn 5.


delivery_note = ""
sender_phone = ""
receiver_phone = ""

while True:

    print("""
=========================================================
        HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS
=========================================================
1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê
2. Chuẩn hóa mã đơn hàng
3. Ẩn số điện thoại khách hàng
4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng
5. Thoát chương trình
=========================================================
""")

    choice = input(
        "Mời bạn chọn chức năng (1-5): "
    ).strip()

    match choice:

        case "1":

            sender_name = input(
                "Nhập tên người gửi: "
            )
            sender_phone = input(
                "Nhập SĐT người gửi: "
            )
            pickup_address = input(
                "Nhập địa chỉ lấy hàng: "
            )
            receiver_name = input(
                "Nhập tên người nhận: "
            )
            receiver_phone = input(
                "Nhập SĐT người nhận: "
            )
            delivery_address = input(
                "Nhập địa chỉ giao hàng: "
            )
            delivery_note = input(
                "Nhập ghi chú giao hàng: "
            )
            if sender_name.strip() == "":
                print(
                    "Tên người gửi không được bỏ trống"
                )

            elif sender_phone.strip() == "":
                print(
                    "Số điện thoại người gửi không được bỏ trống"
                )

            elif pickup_address.strip() == "":
                print(
                    "Địa chỉ lấy hàng không được bỏ trống"
                )

            elif receiver_name.strip() == "":
                print(
                    "Tên người nhận không được bỏ trống"
                )

            elif receiver_phone.strip() == "":
                print(
                    "Số điện thoại người nhận không được bỏ trống"
                )

            elif delivery_address.strip() == "":
                print(
                    "Địa chỉ giao hàng không được bỏ trống"
                )

            elif delivery_note.strip() == "":
                print(
                    "Ghi chú giao hàng không được bỏ trống"
                )

            else:

                sender_name = sender_name.strip().title()
                receiver_name = receiver_name.strip().title()
                pickup_address = " ".join(pickup_address.strip().split())
                delivery_address = " ".join(delivery_address.strip().split())
                delivery_note = delivery_note.strip()
                note_length = len(delivery_note)
                note_word_count = len(delivery_note.split())


                print("\n===== BÁO CÁO THỐNG KÊ =====")
                print("Tên người gửi:", sender_name)
                print("Tên người nhận:", receiver_name)
                print("Địa chỉ lấy hàng:", pickup_address)
                print("Địa chỉ giao hàng:", delivery_address)
                print("Ghi chú giao hàng:", delivery_note)
                print("Độ dài ghi chú:", note_length)
                print("Số lượng từ:", note_word_count)
                print("Ghi chú chữ thường:", delivery_note.lower())
                print("Ghi chú chữ hoa:", delivery_note.upper())

        case "2":

            order_code = input(
                "Nhập mã đơn hàng: "
            )

            if order_code.strip() == "":
                print(
                    "Mã đơn hàng không được bỏ trống"
                )

            else:
                original_order_code = (
                    order_code
                )
                order_code = (
                    order_code.strip()
                )
                order_code = (
                    order_code.upper()
                )
                order_code = "-".join(
                    order_code.split()
                )

                if not order_code.startswith(
                    "GRAB-"
                ):
                    order_code = (
                        "GRAB-"
                        + order_code
                    )
                print(
                    "Mã đơn hàng ban đầu:",
                    original_order_code
                )
                print(
                    "Mã đơn hàng chuẩn hóa:",
                    order_code
                )

        case "3":
            if sender_phone == "":
                sender_phone = input(
                    "Nhập SĐT người gửi: "
                )

            if receiver_phone == "":
                receiver_phone = input(
                    "Nhập SĐT người nhận: "
                )

            if sender_phone.strip() == "":
                print(
                    "Số điện thoại người gửi không được bỏ trống"
                )

            elif not sender_phone.isdigit():
                print(
                    "Số điện thoại không hợp lệ"
                )

            elif len(sender_phone) != 10:
                print(
                    "Số điện thoại không hợp lệ: "
                    "Số điện thoại phải có đúng 10 ký tự"
                )
           
            else:
                hidden_sender_phone = (
                    sender_phone[:3]
                    + "*****"
                    + sender_phone[-2:]
                )
                print(
                    "SĐT người gửi:",
                    hidden_sender_phone
                )
            if receiver_phone.strip() == "":
                print(
                    "Số điện thoại người nhận không được bỏ trống"
                )
            elif not receiver_phone.isdigit():
                print(
                    "Số điện thoại không hợp lệ"
                )
            elif len(receiver_phone) != 10:
                print(
                    "Số điện thoại không hợp lệ: "
                    "Số điện thoại phải có đúng 10 ký tự"
                )

            else:
                hidden_receiver_phone = (
                    receiver_phone[:3]
                    + "*****"
                    + receiver_phone[-2:]
                )
                print(
                    "SĐT người nhận:",
                    hidden_receiver_phone
                )

        case "4":
            if delivery_note.strip() == "":
                print(
                    "Chưa có ghi chú giao hàng để tìm kiếm"
                )

            else:
                find_keyword = input(
                    "Nhập từ khóa cần tìm: "
                )
                replace_keyword = input(
                    "Nhập từ khóa thay thế: "
                )
                keyword_count = (
                    delivery_note.count(
                        find_keyword
                    )
                )
                if keyword_count > 0:
                    new_note = (
                        delivery_note.replace(
                            find_keyword,
                            replace_keyword
                        )
                    )
                    print(
                        "Số lần xuất hiện của từ khóa:",
                        keyword_count
                    )
                    print(
                        "Ghi chú sau khi thay thế:"
                    )
                    print(
                        new_note
                    )
                else:
                    print(
                        "Không tìm thấy từ khóa"
                    )

        case "5":
            print(
                "Thoát chương trình"
            )
            break
        case _:
            print(
                "Lựa chọn không hợp lệ"
            )