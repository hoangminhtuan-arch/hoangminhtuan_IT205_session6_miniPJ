qty_laptop = 0
qty_phone = 0
qty_tablet = 0


while True:
    print("===== MENU QUẢN LÝ =====")
    print("1. Xem báo cáo tồn kho hiện tại.")
    print("2. Thực hiện Nhập kho.")
    print("3. Thực hiện Xuất kho.")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoat")

    choice = input("Nhập lựa chọn: ").strip()

    match choice:
        case "1":
            print(f"So luong hien tai cua laptop: {qty_laptop}")

            print(f"So luong hien tai cua phone: {qty_phone}")

            print(f"So luong hien tai cua tablet: {qty_tablet}")

        case "2":

            numbers_a = (input("Ban muốn nhập hàng nào (1-Laptop, 2-Phone, 3-Tablet): ")).strip()
            a = int(numbers_a)

            if(a == 1):
                print(f"ton kho laptop dang la {qty_laptop} may")
            elif(a == 2):
                print(f"Ton kho phone dang la {qty_phone} may")
            elif(a == 3):
                print(f"Ton kho tablet dang la {qty_tablet} may")
            else:
                print("Lua chon khong hop le!!!")
                continue

            while True:
                b = int(input("Moi ban nhap so luong: "))
                if(b >= 0):
                    break
                else:
                    print("So luong khong duoc am! Vui long nhap lai")
            if (a == 1):
                qty_laptop += b
                print(f"So luong don hang sau khi nhap la {qty_laptop} may")
            elif (a == 2):
                qty_phone += b
                print(f"So luong don hang sau khi nhap la {qty_phone} may")
            elif (a == 3):
                qty_tablet += b
                print(f"So luong don hang sau khi nhap la {qty_tablet} may")
            else:
                print("Lua chon khong hop le")
                break
            
        case "3":

            c = int(input("Bạn muốn xuất hàng nào (1-Laptop, 2-Phone, 3-Tablet): "))

            while True:

                d = int(input("Mời bạn nhập số lượng: "))

                if d < 0:
                    print("LỖI! Vui lòng nhập lại")
                    continue

                if c == 1 and d > qty_laptop:
                    print("Không đủ hàng")
                    continue

                elif c == 2 and d > qty_phone:
                    print("Không đủ hàng")
                    continue

                elif c == 3 and d > qty_tablet:
                    print("Không đủ hàng")
                    continue

                break

            if c == 1:
                qty_laptop -= d
                print(f"Số lượng Laptop sau khi xuất là {qty_laptop}")

            elif c == 2:
                qty_phone -= d
                print(f"Số lượng Phone sau khi xuất là {qty_phone}")

            elif c == 3:
                qty_tablet -= d
                print(f"Số lượng Tablet sau khi xuất là {qty_tablet}")

            else:
                print("Lựa chọn không hợp lệ")

        case "4":
            warning = False
            if(0 < qty_laptop < 10):
                print(f"[CẢNH BÁO] Mặt hàng laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm)")
                warning = True

            if(0 < qty_phone < 10):
                print(f"[CẢNH BÁO] Mặt hàng phone sắp hết (Chỉ còn {qty_phone} sản phẩm)")
                warning = True

            if(0 < qty_tablet < 10):
                print(f"[CẢNH BÁO] Mặt hàng tablet sắp hết (Chỉ còn {qty_tablet} sản phẩm)")
                warning = True

            if(warning == False):
                print("Chua co mat hang nao sap het")

        case "5":
            print("Thoat chuong trinh")
            break
        case _:
            print("Lựa chọn không hợp lệ!")