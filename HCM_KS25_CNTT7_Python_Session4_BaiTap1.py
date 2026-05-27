money = int(input("Nhập tổng tiền hóa đơn ban đầu "))
if(money>=500000):
    total_money = money - (money*0.1)
    discount_amount = money - total_money
    print(f"Số tiền được giảm giá: {int(discount_amount)} VNĐ")
    print(f"Tổng tiền khách hàng phải trả {int(total_money)} VNĐ")
else:
    print(f"Tổng tiền khách hàng phải trả {money} VNĐ")