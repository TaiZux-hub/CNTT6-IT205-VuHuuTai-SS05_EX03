# Phân tích và thiết kế giải pháp
# Input

# Người dùng nhập:

# Số lượng phòng học
# Số hàng ghế
# Số ghế mỗi hàng

# Kiểu dữ liệu:

# int
# Output
# In sơ đồ chỗ ngồi bằng dấu *
# Hoặc in thông báo lỗi nếu dữ liệu không hợp lệ
# Edge Cases
# Bẫy 1

# Nếu số lượng phòng <= 0

# So luong phong hoc khong hop le

# → Kết thúc chương trình.

# Bẫy 2

# Nếu số hàng hoặc số ghế <= 0

# Du lieu phong hoc khong hop le. Bo qua phong nay

# → Bỏ qua phòng đó.

# Bẫy 3

# Nếu số hàng hoặc số ghế > 10

# Phong qua lon. Dung nhap du lieu

# → Dừng chương trình.

# Giải pháp
# Dùng vòng lặp for để duyệt từng phòng.
# Dùng if để kiểm tra dữ liệu hợp lệ.
# Dùng vòng lặp lồng nhau để in sơ đồ ghế bằng *.

room_count = int(input("Nhap so luong phong hoc: "))

if room_count <= 0:
    print("So luong phong hoc khong hop le")
    exit()

for room in range(1, room_count + 1):

    print(f"\n=== Phong hoc {room} ===")

    rows = int(input("Nhap so hang ghe: "))

    seats = int(input("Nhap so ghe moi hang: "))

    if rows <= 0 or seats <= 0:
        print("Du lieu phong hoc khong hop le. Bo qua phong nay")
        continue

    # Edge Case 3:
    # Phong hoc qua lon
    if rows > 10 or seats > 10:
        print("Phong qua lon. Dung nhap du lieu")
        break

    # In so do ghe
    print("\nSo do cho ngoi:")

    for row in range(rows):

        for seat in range(seats):
            print("*", end=" ")

        print()
