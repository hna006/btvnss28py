class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id=id
        self.name =name
        self.price =price
        self.quantity_sold =quantity_sold
        self.discount =discount
        self.total_revenue =0
        self.revenue_type=""
        self.calculate_revenue()
        self.classify_revenue()
    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        if revenue<0:
            revenue =0
        self.total_revenue =revenue
    def classify_revenue(self):
        if self.total_revenue <5000000:
            self.revenue_type= "Thấp"
        elif self.total_revenue< 20000000:
            self.revenue_type ="Trung bình"
        elif self.total_revenue <50000000:
            self.revenue_type ="Khá"
        else:
            self.revenue_type= "Cao"
class ProductManager:
    def __init__(self):
        self.products = []
    def add_sample_data(self):
        sample = [
            ("SP001", "Laptop Dell",15000000,3, 2000000),
            ("SP002", "Chuột Logitech",350000, 20,500000),
            ("SP003", "Bàn phím cơ AKKO", 1200000,10, 1000000),
            ("SP004", "Màn hình Samsung", 4500000,5, 0),
            ("SP005", "Tai nghe Sony", 2500000,1, 0),
        ]
        for id, name, price, qty, discount in sample:
            product = Product(id, name, price, qty, discount)
            self.products.append(product)
    def add_product(self):
        id = input("Nhập mã sản phẩm: ")
        name = input("Nhập tên sản phẩm: ")
        price = float(input("Nhập giá bán: "))
        quantity = int(input("Nhập số lượng đã bán: "))
        discount = float(input("Nhập giảm giá: "))
        product = Product(id, name, price, quantity, discount)
        self.products.append(product)
        print("Thêm sản phẩm thành công!")
    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        print("{:<8} {:<20} {:<10} {:<10} {:<10} {:<15} {:<10}".format(
            "Mã SP", "Tên SP", "Giá", "SL bán", "Giảm giá", "Doanh thu", "Loại"))
        for p in self.products:
            print("{:<8} {:<20} {:<10} {:<10} {:<10} {:<15} {:<10}".format(
                p.id, p.name, p.price, p.quantity_sold, p.discount, p.total_revenue, p.revenue_type))
manager = ProductManager()
manager.add_sample_data()
while True:
    print("================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("7. Thoát")
    print("=====================================")
    choice = input("Nhập lựa chọn của bạn: ")
    match choice:
        case "1":
            manager.show_all()
        case "2":
            manager.add_product()
        case "7":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
