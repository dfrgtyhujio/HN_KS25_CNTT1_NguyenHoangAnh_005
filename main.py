from tabulate import tabulate

class Booking:
    def __init__(self, id, customer_name, room_number, room_price, nights, service_fee, discount):
        self.id = id
        self.customer_name = customer_name
        self.room_number = room_number
        self.room_price = room_price
        self.nights = nights
        self.service_fee = service_fee
        self.discount = discount
        
        self.total_rent = 0.0
        self.rent_type = ""
        
        self.calculate_total_rent()
        self.classify_rent()
        
    def calculate_total_rent(self):
        self.total_rent = self.room_price * self.nights + self.service_fee - self.discount 

    def classify_rent(self):
        if self.total_rent <= 1000000:
            self.rent_type = "Tiết kiệm"
        elif self.total_rent <= 3000000:
            self.rent_type = "Tiêu chuẩn"
        elif self.total_rent <= 7000000:
            self.rent_type = "Cao cấp"
        else:
            self.rent_type = "VIP"


class BookingManager:
    def __init__(self):
        self.bookings = []
        
    def display_list(self, list):
        lst = []
        for i in list:
            lst.append([i.id, i.customer_name, i.room_number, i.room_price, i.nights, i.service_fee, i.discount, i.total_rent, i.rent_type])
        print("\n" + tabulate(lst,  headers = ["Mã đặt phòng", "Họ tên khách hàng", "Số phòng", "Giá phòng một đêm", "Số đêm thuê", "Phụ phí dịch vụ", "Giảm giá", "Tổng tiền thuê", "Phân loại tiền thuê"], tablefmt = "github"))

    def input_str(self, prompt):
        while True:
            value = input(prompt).strip().title()
            if not value:
                print("Dữ liệu không được để trống")
                continue
            return value
        
    def input_float(self, prompt, min_value):
        while True:
            try:
                value = float(input(prompt))
                if value < min_value:
                    print(f"Dữ liệu phải lớn hơn hoặc bằng {min_value}")
                    continue
                return value
            except ValueError:
                print("Dữ liệu phải là một số thực")
                
    def input_int(self, prompt, min_value, max_value):
        while True:
            try:
                value = int(input(prompt))
                if value < min_value or value > max_value:
                    print(f"Dữ liệu phải nằm trong khoảng {min_value} đến {max_value}")
                    continue
                return value
            except ValueError:
                print("Dữ liệu phải là một số nguyên")
                
    def find_id(self, id):
        for i in self.bookings:
            if id == i.id:
                return i
        return None

    def show_all(self):
        if not self.bookings:
            print("Danh sách đặt phòng đang rỗng!")
            return
        self.display_list(self.bookings)
    
    def add_booking(self):
        while True:
            id = input("Nhập mã đặt phòng: ").strip().upper()
            if not id:
                print("Dữ liệu không được để trống")
                continue
            if self.find_id(id):
                print("Mã đặt phòng đã tồn tại")
                continue
            break
        
        customer_name = self.input_str("Nhập họ tên khách hàng: ")
        room_number= self.input_int("Nhập số phòng: ", 0, 9999)
        room_price= self.input_float("Nhập giá phòng một đêm: ", 0)
        nights = self.input_int("Nhập số đêm thuê: ", 1, 365)
        service_fee = self.input_float("Nhập phụ phí dịch vụ: ", 0)
        discount = self.input_float("Nhập giảm giá: ", 0)
        
        new_booking = Booking(id, customer_name, room_number, room_price, nights, service_fee, discount)
        self.bookings.append(new_booking)
        print("\nThêm đặt phòng thành công!")
        
    
    def update_booking(self):
        if not self.bookings:
            print("Danh sách đặt phòng đang rỗng!")
            return
        
        update_id = input("Nhập mã đặt phòng cần cập nhật: ").strip().upper()
        
        booking = self.find_id(update_id)
        if not booking:
            print("Không tìm thấy đặt phòng cần cập nhật!")
            return
        else:
            booking.room_price= self.input_float("Nhập giá phòng một đêm mới: ", 0)
            booking.nights = self.input_int("Nhập số đêm thuê mới: ", 1, 365)
            booking.service_fee = self.input_float("Nhập phụ phí dịch vụ mới: ", 0)
            booking.discount = self.input_float("Nhập giảm giá mới: ", 0)
            booking.calculate_total_rent()
            booking.classify_rent()
            
            print("\nCập nhật đặt phòng thành công!")
        
    def delete_booking(self):
        if not self.bookings:
            print("Danh sách đặt phòng đang rỗng!")
            return
        
        delete_id = input("Nhập mã đặt phòng cần xóa: ").strip().upper()
        
        booking = self.find_id(delete_id)
        if not booking:
            print("Không tìm thấy đặt phòng cần xóa!")
            return
        else:
            confirm = input("Bạn có chắc muốn xóa đặt phòng này không? (Y/N): ").strip().lower()
            if confirm == "y":
                self.bookings.remove(booking)
                print("Xóa đặt phòng thành công!")
            elif confirm == 'n':
                print("Đã hủy thao tác xóa!")
            else:
                print("Lựa chọn không hợp lệ")
        
    def search_booking(self):
        if not self.bookings:
            print("Danh sách đặt phòng đang rỗng!")
            return
        
        while True:
            print("1. Tìm kiếm theo tên")
            print("2. Tìm kiếm theo số phòng")
            print("3. Thoát")
            s_choice = input("Nhập lựa chọn của bạn: ").strip()
            
            if s_choice == "1":        
                keyword = input("Nhập tên cần tìm: ").lower()
                matched_booking = []
                for i in self.bookings:
                    if keyword in i.customer_name.lower():
                        matched_booking.append(i)
                if not matched_booking:
                    print("Không tìm thấy đặt phòng phù hợp!")
                else:
                    self.display_list(matched_booking)
            
            elif s_choice == "2":
                keyword = self.input_int("Nhập số phòng cần tìm: ", 0, 9999)
                matched_booking = []
                for i in self.bookings:
                    if keyword == i.room_number:
                        matched_booking.append(i)
                if not matched_booking:
                    print("Không tìm thấy đặt phòng phù hợp!")
                else:
                    self.display_list(matched_booking)
            else:
                break


booking_list = [
    Booking('B01', 'Nguyễn Hoàng Anh', 101, 50000, 5, 2000, 5000),
    Booking('B02', 'Nguyễn Hoàng Long', 102, 60000000, 6, 0, 90000),
    Booking('B03', 'Nguyễn Hoàng Linh', 103, 2000000, 2, 10000, 0)
]
manage_booking = BookingManager()
manage_booking.bookings = booking_list

def show_menu():
    print("\n================ MENU ================")
    print("1. Hiển thị danh sách đặt phòng")
    print("2. Thêm đặt phòng mới")
    print("3. Cập nhật đặt phòng")
    print("4. Xóa đặt phòng")
    print("5. Tìm kiếm đặt phòng")
    print("6. Thoát")
    print("=====================================")
    
def main():
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == "1":
            manage_booking.show_all()
            
        elif choice == "2":
            manage_booking.add_booking()
        
        elif choice == "3":
            manage_booking.update_booking()
            
        elif choice == "4":
            manage_booking.delete_booking()
        
        elif choice == "5":
            manage_booking.search_booking()
            
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý đặt phòng khách sạn!")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại")
            
if __name__ == "__main__":
    main()
        
        
    
    