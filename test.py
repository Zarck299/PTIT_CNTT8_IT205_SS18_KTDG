#dữ liệu ban đầu
products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]
def display_products(product_list):
    """In danh sách sản phẩm"""
    #danh sach rong
    if len(product_list) == 0:
        print("Cửa hàng hiện chưa có sản phẩm nào")
        return
    print("-------Danh sách sản phẩm-------")
    print("ID   |Tên sản phẩm       | Giá bán\n")
    for i, index in enumerate(product_list, start=1):
        print(
            f"{products['id']:<5}|"
            f"{products['name']:<20}|"
            f"{products['price']}"
        )
#hàm thêm mới:
def add_products(product_list):
    """Thêm sản phẩm"""
    print("-------Thêm sản phẩm mới-------")
    add_id = input("Nhập mã sản phẩm(ID): ").strip().upper()
    if find_product_by_id(product_list, add_id) != -1:
        print("Sản phẩm đã có trong danh sách")
        return
    if len(add_id) == 0:
        print("Mã sản phẩm không được để trống!")
        return
    product_name = input("Nhập tên sản phẩm: ").strip().title()
    if len(product_name) == 0:
        print("Tên sản phẩm không được để trống!")
        return
    try:
        product_price = int(input("Nhập giá sản phẩm: "))
    except ValueError:
        print("Giá phải là số.")
        return
    if product_price <= 0:
        print("Gía sản phẩm phải lớn hơn 0")
        return
    new_product = {
        "id" : add_id,
        "name" : product_name,
        "price": product_price
    }
    product_list.append(new_product)
#hàm cập nhật:
def find_product_by_id(product_list, product_id):
    for i, product in enumerate(product_list):
        if product["id"] == product_id:
            return i
    return -1
def update_price_by_id(product_list):
    """Cập nhật giá sản phẩm"""
    print("----------Cập nhật giá sản phẩm----------")
    update_id = input("Nhập mã sản phẩm cần sửa giá: ").strip().upper()
    index = find_product_by_id(product_list, update_id)
    if index == -1:
        print(f"Không tìm thấy sản phẩm có mã [{update_id}]")
        return
    print(f"Tìm thấy sản phẩm: {product_list[index]['name']} (Gía hiện tại: {product_list[index]['price']})")
    new_price = int(input("Nhập giá mới: "))
    product_list[index]["price"] = new_price
    print("Cập nhật giá thành công!")
#hàm chính:
def main():
    while True:
        print("\n=====================================")
        print("           Quản lí cửa hàng          ")
        print("=====================================")
        print("1. Xem danh sách sản phẩm hiện có")
        print("2. Thêm mới 1 sản phẩm")
        print("3. Cập nhật giá 1 sản phẩm")
        print("4. Thoát chương trình")
        print("=====================================")
        try:
            choice = int(input("Vui lòng chọn giao dịch (1-4): "))
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu số.")
            continue
        if choice == 1:
            display_products(products)
        elif choice == 2:
            add_products(products)
        elif choice == 3:
            update_price_by_id(products)
        elif choice == 4:
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ!")
main()