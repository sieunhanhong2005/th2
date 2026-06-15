product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000",
    "P05-Cáp Sạc Chi-200000VND-4.2"
]

def parse_product(product_str):
    parts = product_str.split('-')
    if len(parts) != 4:
        raise IndexError(f"Bỏ qua sản phẩm {parts[0] if len(parts) > 0 else 'Không rõ mã'} do sai cấu trúc dữ liệu")
    
    code, name, price_str, rating_str = parts
    
    if not price_str.isdigit():
        raise ValueError(f"Bỏ qua sản phẩm {code} do giá tiền chứa ký tự không hợp lệ")
        
    try:
        price = int(price_str)
        rating = float(rating_str)
    except ValueError:
        raise ValueError(f"Bỏ qua sản phẩm {code} do lỗi định dạng số")
        
    return {"code": code, "name": name, "price": price, "rating": rating}

def display_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    for item in product_list:
        try:
            prod = parse_product(item)
            template = "Mã: {code:<10} | Tên: {name:<23} | Giá: {price_formatted} VND | Rating: {rating}*"
            prod["price_formatted"] = f"{prod['price']:,}"
            print(template.format_map(prod))
        except (IndexError, ValueError) as e:
            print(e)

def sort_products():
    print("--- SẮP XẾP SẢN PHẨM ---")
    valid_products = []
    
    for item in product_list:
        try:
            prod = parse_product(item)
            valid_products.append((item, prod))
        except (IndexError, ValueError):
            continue
            
    valid_products.sort(key=lambda x: (-x[1]["rating"], x[1]["price"]))
    
    global product_list
    product_list = [x[0] for x in valid_products]
    
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for idx, item in enumerate(product_list, 1):
        print(f"{idx}. {item}")

def calculate_total_value():
    print("--- TỔNG GIÁ TRỊ KHO ---")
    prices = []
    for item in product_list:
        try:
            prod = parse_product(item)
            prices.append(prod["price"])
        except (IndexError, ValueError):
            continue
            
    if not prices:
        total = 0
    else:
        total = functools.reduce(lambda acc, curr: acc + curr, prices)
        
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")

def main():
    while True:
        print("============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        if choice == "1":
            display_labels()
        elif choice == "2":
            sort_products()
        elif choice == "3":
            calculate_total_value()
        elif choice == "4":
            print("Hệ thống đã đóng.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
