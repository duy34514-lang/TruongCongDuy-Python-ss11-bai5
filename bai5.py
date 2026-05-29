product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:

    print("""
===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm
2. Bán sản phẩm cho khách hàng
3. Xử lý đổi trả sản phẩm
4. Áp dụng giảm giá cho sản phẩm
5. Nhập thêm hàng vào kho cửa hàng
6. Thoát chương trình
""")

    try:
        choice = int(input('Chọn từ 1-6: '))
    except ValueError:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
        continue
    if choice not in [1, 2, 3, 4, 5, 6]:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại!')
        continue

    match choice:

        case 1:

            if len(product_list) == 0:
                print('Danh sách sản phẩm hiện đang trống.')

            else:
                print('Danh sách sản phẩm hiện tại:')
                for i, item in enumerate(product_list):
                    if item['quantity'] == 0:
                        status = 'Hết hàng'
                    elif item['quantity'] <= 5:
                        status = 'Sắp hết hàng'
                    else:
                        status = 'Còn hàng'

                    print(
                        f"{i + 1}. "
                        f"Mã SP: {item['product_id']} | "
                        f"Tên: {item['product_name']} | "
                        f"Giá: {item['price']} | "
                        f"Tồn kho: {item['quantity']} | "
                        f"Đã bán: {item['sold']} | "
                        f"Đổi trả: {item['returned']} | "
                        f"Giảm giá: {item['discount']}% | "
                        f"Trạng thái: {status}"
                    )

        case 2:

            search_id = input(
                'Nhập mã sản phẩm khách muốn mua: '
            ).strip().upper()
            flag_sell = -1

            for item in product_list:

                if item['product_id'] == search_id:
                    flag_sell = 1
                    try:
                        buy_quantity = int(
                            input('Nhập số lượng khách mua: ')
                        )
                    except ValueError:
                        print('Số lượng mua không hợp lệ')
                        break

                    if buy_quantity <= 0:
                        print('Số lượng mua không hợp lệ')
                        break

                    if buy_quantity > item['quantity']:
                        print('Số lượng trong kho không đủ để bán')
                        break

                    final_price = (
                        item['price']
                        * (100 - item['discount'])
                        / 100
                    )

                    total_price = final_price * buy_quantity
                    item['quantity'] -= buy_quantity
                    item['sold'] += buy_quantity

                    print('Bán sản phẩm thành công')
                    print(f'Tổng tiền khách cần thanh toán: {total_price}')
                    break

            if flag_sell == -1:
                print('Không tìm thấy sản phẩm cần bán')

        case 3:

            search_id = input(
                'Nhập mã sản phẩm khách muốn đổi/trả: '
            ).strip().upper()
            flag_return = -1
            for item in product_list:

                if item['product_id'] == search_id:
                    flag_return = 1
                    try:
                        return_quantity = int(
                            input('Nhập số lượng đổi/trả: ')
                        )
                    except ValueError:
                        print('Số lượng đổi/trả không hợp lệ')
                        break

                    if return_quantity <= 0:
                        print('Số lượng đổi/trả không hợp lệ')
                        break

                    if return_quantity > item['sold']:
                        print(
                            'Số lượng đổi/trả không được vượt quá số lượng đã bán'
                        )
                        break
                    item['sold'] -= return_quantity
                    item['quantity'] += return_quantity
                    item['returned'] += return_quantity
                    refund_price = (
                        item['price']
                        * (100 - item['discount'])
                        / 100
                    )
                    total_refund = refund_price * return_quantity
                    print('Xử lý đổi/trả thành công')
                    print(f'Số tiền hoàn lại: {total_refund}')

                    break

            if flag_return == -1:
                print('Không tìm thấy sản phẩm cần đổi trả')

        case 4:

            search_id = input(
                'Nhập mã sản phẩm cần áp dụng giảm giá: '
            ).strip().upper()
            flag_discount = -1
            for item in product_list:

                if item['product_id'] == search_id:

                    flag_discount = 1

                    try:
                        discount = int(
                            input('Nhập phần trăm giảm giá: ')
                        )

                    except ValueError:
                        print('Phần trăm giảm giá không hợp lệ')
                        break

                    if discount < 0 or discount > 70:
                        print('Phần trăm giảm giá không hợp lệ')
                        break

                    item['discount'] = discount

                    print('Áp dụng giảm giá thành công')

                    break

            if flag_discount == -1:
                print('Không tìm thấy sản phẩm cần áp dụng giảm giá')

        case 5:

            search_id = input(
                'Nhập mã sản phẩm cần nhập thêm: '
            ).strip().upper()

            flag_import = -1

            for item in product_list:

                if item['product_id'] == search_id:

                    flag_import = 1

                    try:
                        import_quantity = int(
                            input('Nhập số lượng nhập thêm: ')
                        )

                    except ValueError:
                        print('Số lượng nhập kho không hợp lệ')
                        break

                    if import_quantity <= 0:
                        print('Số lượng nhập kho không hợp lệ')
                        break

                    item['quantity'] += import_quantity

                    print('Nhập thêm hàng thành công')
                    print(f'Tồn kho mới: {item["quantity"]}')

                    break

            if flag_import == -1:
                print('Không tìm thấy sản phẩm cần nhập kho')

        case 6:
            print('Thoát chương trình.')
            break
