# Vi phạm tính đóng gói (Encapsulation)
# Dấu __ ở đầu tên thuộc tính sẽ kích hoạt Name Mangling, Python sẽ tự đổi tên nội bộ thành:_CoffeeOrder__total_amount giúp hạn chế việc truy cập trực tiếp từ bên ngoài.
# sử dụng @property khi print(order.total_amount) vẫn đọc được giá trị nhưng không thể sửa trực tiếp.
# Python tạo ra một Instance Attribute mới tên là vat_rate chỉ thuộc về đối tượng hiện tại.

class CoffeeOrder:
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate


order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

order_table1.add_item(50000)
order_table2.add_item(30000)

print("Tổng tiền bàn 1:", order_table1.total_amount)

try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể sửa trực tiếp tổng tiền hóa đơn!")

CoffeeOrder.update_vat_rate(0.08)

print("\n=== THÔNG TIN HÓA ĐƠN ===")

print(
    f"{order_table1.table_number}: "
    f"VAT={order_table1.vat_rate * 100:.0f}% | "
    f"Tổng thanh toán={order_table1.calculate_final_bill():,.0f} VNĐ"
)

print(
    f"{order_table2.table_number}: "
    f"VAT={order_table2.vat_rate * 100:.0f}% | "
    f"Tổng thanh toán={order_table2.calculate_final_bill():,.0f} VNĐ"
)