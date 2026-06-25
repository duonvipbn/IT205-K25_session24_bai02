'''
(1) Phân tích lỗi (Code Review)
Hậu quả đối với cơ sở dữ liệu và phép toán:

Dữ liệu mất tính toàn vẹn, gây sai lệch sổ sách (điểm âm khiến khách hàng bị trừ điểm vô lý).

Gán giá trị sai kiểu dữ liệu (chuỗi "một trăm") sẽ lập tức gây crash hệ thống (TypeError) ở các toán toán cộng dồn += sau đó.

Decorator để tạo bộ lọc kiểm duyệt dữ liệu:

Cần sử dụng cặp decorator là @property (để tạo Getter) và @<tên_thuộc_tính>.setter (ở đây là @points.setter) để tạo Setter kiểm duyệt dữ liệu trước khi gán.

Truyền tham số self bị coi là dư thừa và thiết kế tồi vì:

Hàm này chỉ kiểm tra logic của một con số (bill_amount) truyền từ ngoài vào, hoàn toàn không truy cập hay thay đổi bất kỳ trạng thái nào (như tên, điểm) của một đối tượng thẻ thành viên cụ thể.

Decorator chuyển đổi và sự khác biệt:

Cần dùng decorator @staticmethod.

Sự khác biệt với @classmethod: * @staticmethod không nhận bất kỳ tham số mặc định nào (self hay cls), hoạt động hoàn toàn độc lập như một hàm thông thường được gom nhóm vào class vì lý do logic.

@classmethod bắt buộc phải nhận tham số đầu tiên là cls đại diện cho Class, dùng khi cần truy cập hoặc sửa đổi các thuộc tính dạng Class Attribute.


'''
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        if isinstance(points, int) and points >= 0:
            self.__points = points
        else:
            self.__points = 0

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


card1 = MemberCard("Le Van C", 100)

card1.points = -50 
card1.points = "một trăm"

result = MemberCard.is_eligible_for_voucher(250000)

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")
print(f"Hóa đơn 250k có được tặng Voucher không? {result}")