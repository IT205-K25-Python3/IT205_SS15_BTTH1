inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):

    global inventory_stock
    inventory_stock += amount
    return True

def calculate_final_price(quantity, price):

    sub_total = quantity * price
    
    discount = 0.0
    if sub_total >= 1000:
        discount = sub_total * 0.10
    
    after_discount = sub_total - discount
    
    vat = after_discount * 0.08
    final_total = after_discount + vat
    
    
    return final_total, sub_total, discount, vat

def process_sale(quantity, price):

    global inventory_stock, total_revenue
    
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    
    final_total, sub_total, discount, vat = calculate_final_price(quantity, price)
    
    inventory_stock -= quantity
    total_revenue += final_total
    
    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price:.1f}")
    print(f"Tạm tính: ${sub_total:.1f}")
    
    if discount > 0:
        print(f"Giảm giá (10%): ${discount:.1f}")
    
    print(f"Thuế VAT (8%): ${vat:.1f}")
    print(f"Tổng thanh toán: ${final_total:.1f}")
    print("Đã bán thành công!")
    
    return True

def print_report():

    global inventory_stock, total_revenue
    print("BÁO CÁO KINH DOANH")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue:.1f}")

def get_valid_positive_number(prompt):

    while True:
        user_input = input(prompt)
        try:
            value = float(user_input)
            if value <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue
            return value
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ.")

def main():

    while True:
        print(" TECHSTORE MANAGEMENT SYSTEM ".center(50, "="))
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng (Tính toán hóa đơn)")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            print(" NHẬP HÀNG ")
            try:
                amount = get_valid_positive_number("Nhập số lượng sản phẩm muốn thêm: ")
                amount = int(amount) if amount.is_integer() else amount
                
                add_stock(amount)
                print(f"Đã nhập thành công {amount} sản phẩm.")
                print(f"Tồn kho hiện tại: {inventory_stock}")
            except ValueError:
                print("Đã xảy ra lỗi khi xử lý dữ liệu.")
                
        elif choice == '2':
            print(" BÁN HÀNG ")
            try:
                quantity = get_valid_positive_number("Nhập số lượng mua: ")
                quantity = int(quantity) if quantity.is_integer() else quantity
                
                price = get_valid_positive_number("Nhập đơn giá ($): ")
                
                process_sale(quantity, price)
            except ValueError:
                print("Đã xảy ra lỗi khi xử lý dữ liệu.")
                
        elif choice == '3':
            print_report()
            
        elif choice == '4':
            print("Thoát chương trình")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")

if __name__ == "__main__":
    main()