qty_laptop = 0
qty_phone = 0 
qty_tablet = 0
active = True

while True:
    print("""
    1. Xem báo cáo tồn kho
    2. Nhập kho 
    3. Xuất kho 
    4. Cảnh báo hàng tồn kho thấp 
    5.Thoát chương trình 
    """)

    choice = input("Nhập Lựa chọn của bạn")
    if choice == "1":
        laptop_bar = ""
        phone_bar = ""
        tablet_bar = ""

        for dots in range(qty_laptop):
            laptop_bar = laptop_bar + "*"
        for dots in range(qty_phone):
            phone_bar = phone_bar + "*"
        for dots in range(qty_tablet):
            tablet_bar = tablet_bar + "*"
        
        print(f"Laptop ({qty_laptop}) : {laptop_bar}")
        print(f"Phone ({qty_phone}) : {phone_bar}")
        print(f"Tablet ({qty_tablet}) : {tablet_bar}")



    elif choice == "2":
        print("\nChọn mặt hàng: 1-Laptop, 2-Phone, 3-Tablet")
        while True:
            item_choice = input("Nhập lựa chọn: ")
            if item_choice.strip() == "" or item_choice.isalpha():
                print("Nhap lai")
            elif item_choice == "1" or item_choice == "2" or item_choice == "3":
                break
        
        while True:
            amount = input("Nhập số lượng cần nhập: ")
            if amount.strip() == "" or amount.isalpha():
                print("Nhap lai!")
            elif amount >= "0":
                amount = int(amount)
                break
            else:
                 print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
        if item_choice == '1': 
            amount = int(amount)
            qty_laptop += amount
        elif item_choice == '2': 
            amount = int(amount)
            qty_phone += amount
        elif item_choice == '3': 
            amount = int(amount)
            qty_tablet += amount
        else: 
            print("Lựa chọn không hợp lệ!")
    elif choice == "3":
        print("\nChọn mặt hàng: 1-Laptop, 2-Phone, 3-Tablet")
        while True:
            item_choice = input("Nhập lựa chọn: ")
            if item_choice.strip() == "" or item_choice.isalpha():
                print("Nhap lai")
            elif item_choice == "1" or item_choice == "2" or item_choice == "3":
                break
        while True:
            amount = input("Nhập số lượng cần xuất: ")
            if amount.isalpha() or amount.strip() == "":
                print("De nghi nhap dung dinh dang")
            elif amount >= "0":
                amount = int(amount)
                break
            else:
              print("Số lượng không hợp lệ, vui lòng nhập lại!")
        
        if item_choice == "1":
            if int(amount) > int(qty_laptop): 
                print("Không đủ hàng!")
            elif int(amount) <= int(qty_laptop): 
                amount = int(amount)
                qty_laptop -= amount
        elif item_choice == "2":
            if int(amount) > int(qty_phone): 
                print("Không đủ hàng!")
            elif int(amount) <= int(qty_phone): 
                amount = int(amount)
                qty_phone -= amount
        elif item_choice == "3":
            if int(amount) > int(qty_tablet): 
                print("Không đủ hàng!")
            elif int(amount) <= int(qty_tablet): 
                amount = int(amount)
                qty_tablet -= amount
        
        else: 
            print("Lựa chọn không hợp lệ!")
    elif choice == "4":
        if qty_laptop < 10:
            print(f"[CẢNH BÁO] MẶT HÀNG LAPTOP SẮP HẾT CHỈ CÒN {qty_laptop} sản phẩm")
        if qty_phone < 10:
            print(f"[CẢNH BÁO] MẶT HÀNG ĐIỆN THOẠI SẮP HẾT CHỈ CÒN {qty_phone} sản phẩm")
        if qty_tablet < 10:
            print(f"[CẢNH BÁO] MẶT HÀNG MÁY TÍNH BẢNG SẮP HẾT CHỈ CÒN {qty_tablet} sản phẩm")
    elif choice == "5":
        print("Kết thúc chương trình")
        break
    else:
        print("Đề nghị nhập đúng định dạng")
        


