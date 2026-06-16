
class CoffeeOrder:
    # Class Attribute - VAT dung chung cho toan he thong
    vat_rate = 0.10

    # Ham khoi tao
    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    # Them mon vao hoa don
    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Property chi doc tong tien
    @property
    def total_amount(self):
        return self.__total_amount

    # Tinh tong tien sau khi cong VAT
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    # Class Method cap nhat VAT cho toan bo hoa don
    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate
            print(f"\nDa cap nhat VAT moi: {new_rate * 100}%")
        else:
            print("VAT khong hop le!")

# Tao hoa don cho 2 ban
order_table1 = CoffeeOrder("Ban 1")
order_table2 = CoffeeOrder("Ban 2")


order_table1.add_item(50000)
order_table1.add_item(25000)

order_table2.add_item(30000)
order_table2.add_item(15000)

print("===== HOA DON TRUOC KHI DOI VAT =====")
print(f"{order_table1.table_number}: {order_table1.total_amount} VND")
print(f"{order_table2.table_number}: {order_table2.total_amount} VND")

print(f"VAT hien tai Ban 1: {order_table1.vat_rate}")
print(f"VAT hien tai Ban 2: {order_table2.vat_rate}")

# Thu gian lan sua tong tien
print("\n===== KIEM TRA BAO MAT =====")

try:
    order_table1.total_amount = 0
except AttributeError:
    print("Khong the sua truc tiep tong tien hoa don!")

print(f"So tien Ban 1 van la: {order_table1.total_amount} VND")

CoffeeOrder.update_vat_rate(0.08)

print("\n===== SAU KHI CAP NHAT VAT =====")
print(f"VAT Ban 1: {order_table1.vat_rate}")
print(f"VAT Ban 2: {order_table2.vat_rate}")

print("\n===== HOA DON CUOI CUNG =====")
print(
    f"{order_table1.table_number}: "
    f"{order_table1.calculate_final_bill()} VND"
)

print(
    f"{order_table2.table_number}: "
    f"{order_table2.calculate_final_bill()} VND"
)

