print("===== SÀNG LỌC TIỀN PHẪU THUẬT =====")

age = int(input("Nhập tuổi bệnh nhân: "))
systolic_bp = int(input("Nhập huyết áp tâm thu: "))
blood_sugar = int(input("Nhập đường huyết: "))

if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    if age < 75 and 90 <= systolic_bp <= 140 and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")



# if age < 0 or systolic_bp < 0 or blood_sugar < 0:
#     print("Dữ liệu nhập vào không hợp lệ")
# else:
#     if age < 75:
#         if 90 <= systolic_bp <= 140:
#             if blood_sugar < 150:
#                 print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
#             else:
#                 print("TỪ CHỐI PHẪU THUẬT")
#         else:
#             print("TỪ CHỐI PHẪU THUẬT")
#     else:
#         print("TỪ CHỐI PHẪU THUẬT")
# => Gây rối, dễ sai.