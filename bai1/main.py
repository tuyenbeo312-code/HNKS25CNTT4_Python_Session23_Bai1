from datetime import datetime
from utils.file_helper import create_log_dir
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta

shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00",
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00",
    },
]
print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS ======")
create_log_dir("logs")
print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")
for shipment in shipments:
    distance = calculate_distance(
        shipment["from_lat"],
        shipment["from_lon"],
        shipment["to_lat"],
        shipment["to_lon"],
    )
    eta = predict_eta(shipment["depart"], distance)
    deadline = datetime.strptime(shipment["deadline"], "%Y-%m-%d %H:%M:%S")
    print(f"[CHUYẾN XE {shipment['id']}]")
    print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
    print(f" + Dự kiến cập bến (ETA): {eta}")
    if eta <= deadline:
        print(" + Trạng thái: AN TOÀN")
    else:
        print(" + Trạng thái: CẢNH BÁO")
# ? câu 1
# from math import * sẽ import toàn bộ hàm từ thư viện math sẽ dẽ trùng tên hàm và các biến đã đặt trong file, em sẽ import đúng hàm cần dùng
# ? câu 2
# để biến thư mục thường thành Package trong python thì cần có __init__.py, khi có file này nó sẽ đánh dấu
# thư mục là 1 package có phép import và nạp đc các hàm hoặc các thư viện
# ? câu 3
"""
bai1

--- main.py
--- core
    + __init__.py
    + employee.py
    + attendance.py
    
--- utils
    + __init__.py
    + file_helper.py

"""
