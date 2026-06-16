members = [
    {
        "card_id": "RC01",
        "name": "Nguyen Van A",
        "points": 150
    },
    {
        "card_id": "RC02",
        "name": "Tran Thi B",
        "points": 20
    }
]

class MemberCard:
    point_value_vnd = 1000
    
    def __init__(self, card_id, name, points):
        self.card_id = card_id
        self.name = name
        self.__points = points 
        self.__tier = 'Standard'
        
    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier
    
    @staticmethod
    def is_valid_card_id(card_id):
        if card_id.startswith("RC") and card_id[2:].isdigit() and len(card_id) == 4:
            return True
        return False
    
def tier_list(points):
    if points >= 100:
        return "VIP"
    return "Standard"

def display_members(members):
    for i, member in enumerate(members, start=1):
        tier = tier_list(member['points'])
        print(f"{i}. Mã: {member['card_id']} | Tên: {member['name']:<15} | Điểm: {member['points']:<3} | Hạng: {tier}")
        
def add_member(members):
    print("--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
    new_id = input("Nhập mã thẻ: ").upper()
    if not MemberCard.is_valid_card_id(new_id):
        print("Mã thẻ phải bắt đầu bằng chữ RC và theo sau là 2 chữ số tối đa 4 ký tự!")
        return
    for member in members:
        if member["card_id"] == new_id:
            print("Mã thẻ đã tồn tại trong hệ thống!")
            print("Vui lòng kiểm tra lại.")
            return
    
    new_name = input("Nhập tên khách hàng: ").strip()
    
    print("Đăng ký thẻ thành viên thành công!")
    members.append({
        "card_id": new_id,
        "name": new_name,
        "points": 0
    })
    
def earn_points(bill_amount):
    points_earned = int(bill_amount / 10000)
    return points_earned
    
def member_earn(list):
    print("--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
    pay_id = input("Nhập mã thẻ: ").strip().upper()
    
    member = None
    for m in list:
        if m["card_id"] == pay_id:
            member = m
            break
            
    if not member:
        print("Mã thẻ không tồn tại")
        return

    try:
        bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
        if bill_amount < 0:
            print("Tổng tiền hóa đơn không được âm")
            return
    except ValueError:
        print("Tổng tiền hóa đơn không hợp lệ")
        return
    
    member['points'] = member.get('points', 0) + earn_points(bill_amount)
    tier = tier_list(member['points'])

    print(f"\nKhách hàng: {member['name']}")
    print(f"Hóa đơn: {bill_amount:,} VNĐ")
    print(f"Số điểm tích lũy: {earn_points(bill_amount)}")
    print(f"Tổng điểm hiện tại: {member['points']}")
    print(f"Hạng thẻ hiện tại: {tier}")

    

while True:
    print(""" 
===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====
1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)
6. Thoát chương trình
====================================================== 
""")
    
    choice = input("Chọn chức năng (1-6): ").strip()
    
    if choice == "1":
        display_members(members)
    elif choice == "2":
        add_member(members)
    elif choice == "3":
        member_earn(members)
    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
        break
    else:
        print("Lựa chọn không hợp lệ vui lòng chọn lai!")
