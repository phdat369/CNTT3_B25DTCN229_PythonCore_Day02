#Bai 1: EZ
orders = [
    {"id": "DH01", "name": "iPhone 15 Pro Max", "price": 32000000},
    {"id": "DH02", "name": "Tai nghe AirPods Pro", "price": 5500000},
    {"id": "DH03", "name": "MacBook Pro M3 Max", "price": 65000000},
    {"id": "DH04", "name": "Chuot khong day", "price": 450000},
    {"id": "DH05", "name": "Samsung Galaxy S24", "price": 22000000}
]
total_price = 0
count_vip = 0 
max = orders[0]["price"]
min = orders[0]["price"]
is_suspicious = False
for order in orders:
    total_price += order["price"]
    if order["price"] >= 15000000:
        count_vip += 1
    if order["price"] > max:
        max = order["price"]
        order_max = order
    if order["price"] < min:
        min = order["price"]
        order_min = order
    if order["price"] > 50000000:
        is_suspicious = True
        warning = order
print(f"""
Tong doanh thu: {total_price:,} VND
So don hang VIP (>= 15tr): {count_vip} don
Don hang gia tri CAO NHAT: {order_max["id"]} - {order_max["name"]} - ({order_max["price"]:,} VND)
Don hang gia tri THAP NHAT: {order_min["id"]} - {order_min["name"]} - ({order_min["price"]:,} VND)
CANH BAO RUI RO: Phat hien don {warning["id"]} co gia tri {warning["price"]:,} > 50tr!
KET LUAN CAM CO: Co is_suspicious = {is_suspicious}""")
#Bai 2: so ez

students = [
    {
        "id": "SV01",
        "name": " Nguyen Van An ",
        "email": " an.nguyen@rikkei.edu.vn ",
        "phone": " 0987654321 "
    },
    {
        "id": "SV02",
        "name": " Tran Thi Bich ",
        "email": " bich_gmail.com ",
        "phone": " 0912345678 "
    },
    {
        "id": "SV03",
        "name": " Le Hoang Cuong ",
        "email": " cuong@gmail.com ",
        "phone": " 09876abcde "
    },
    {
        "id": "SV04",
        "name": " Pham Minh Dung ",
        "email": " dung@gmail.com ",
        "phone": " 0355667788 "
    }
]
for student in students:
    name_student = student["name"].strip()
    email_student = student["email"].strip()
    phone_student = student["phone"].strip()
    loi = ""
    if  email_student.count("@") == 0:
        loi = "Thieu @"
    elif not email_student.count("@") == 1:
        loi = "Sai dinh dang"
    elif not (email_student.endswith(".com") or email_student.endswith(".edu.vn")):
        loi = "Duoi email khong hop le"
    if not phone_student.isdigit():
        loi = "SDT chua chu"
    elif len(phone_student) != 10:
        loi = "SDT phai co 10 ky tu"
    elif not phone_student.startswith("0"):
        loi = "SDT phai bat dau bang so 0"
    if loi == "":
        print(f"[{student['id']}] {name_student} | Email: {email_student} | SDT: {phone_student} -> HO SO HOP LE")
    else:
        print(f"[{student['id']}] {name_student} | Email: {email_student} | SDT: {phone_student} -> KHONG HOP LE ({loi})")