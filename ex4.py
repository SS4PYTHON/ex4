lucky_number = 79
max_chance = 5
for i in range (1, max_chance + 1 ):
    your_choice = int(input((f"Lượt đoán {i} - Nhập số của bạn: ")))
    if your_choice == lucky_number:
        print ("=> Chúc mừng! Bạn đã đoán chỉnh xác số may mắn ")
        break
    elif your_choice > lucky_number:
        print("=> Gợi ý: Số của bạn lớn hơn số may măn! ")
    else:    
        print ("=> Gợi ý: Số của bạn nhỏ hơn số may mắn! ")

else:
    print("Bạn đã hết lượt đoán")