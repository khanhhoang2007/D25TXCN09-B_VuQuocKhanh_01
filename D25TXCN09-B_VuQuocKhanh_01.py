import json
import os

DATA_FILE = "data.json"


# ==========================
# XỬ LÝ FILE
# ==========================
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, ensure_ascii=False, indent=4)


# ==========================
# TÍNH TOÁN
# ==========================
def tinh_diem_tb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def xep_loai(diem_tb):
    if diem_tb < 5:
        return "Yếu"
    elif diem_tb < 7:
        return "Trung Bình"
    elif diem_tb < 8:
        return "Khá"
    else:
        return "Giỏi"


# ==========================
# HIỂN THỊ DANH SÁCH
# ==========================
def hien_thi_danh_sach():
    if not students:
        print("\nDanh sách sinh viên trống!")
        return

    print("\n" + "=" * 90)
    print(
        f"{'Mã SV':<10}{'Tên':<25}{'Toán':<10}{'Lý':<10}{'Hóa':<10}{'TB':<10}{'Xếp loại':<15}"
    )
    print("=" * 90)

    for sv in students:
        print(
            f"{sv['id']:<10}"
            f"{sv['ten']:<25}"
            f"{sv['diem_toan']:<10}"
            f"{sv['diem_ly']:<10}"
            f"{sv['diem_hoa']:<10}"
            f"{sv['diem_tb']:<10}"
            f"{sv['xep_loai']:<15}"
        )


# ==========================
# THÊM SINH VIÊN
# ==========================
def them_sinh_vien():
    ma_sv = input("Nhập mã sinh viên: ")

    for sv in students:
        if sv["id"] == ma_sv:
            print("Mã sinh viên đã tồn tại!")
            return

    ten = input("Nhập tên sinh viên: ")

    try:
        toan = float(input("Điểm Toán: "))
        ly = float(input("Điểm Lý: "))
        hoa = float(input("Điểm Hóa: "))

        if not (0 <= toan <= 10 and 0 <= ly <= 10 and 0 <= hoa <= 10):
            print("Điểm phải nằm trong khoảng 0 - 10")
            return

    except ValueError:
        print("Điểm phải là số!")
        return

    diem_tb = tinh_diem_tb(toan, ly, hoa)

    student = {
        "id": ma_sv,
        "ten": ten,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
        "diem_tb": diem_tb,
        "xep_loai": xep_loai(diem_tb),
    }

    students.append(student)
    save_data()

    print("Thêm sinh viên thành công!")


# ==========================
# CẬP NHẬT SINH VIÊN
# ==========================
def cap_nhat_sinh_vien():
    ma_sv = input("Nhập mã sinh viên cần cập nhật: ")

    for sv in students:
        if sv["id"] == ma_sv:

            try:
                sv["diem_toan"] = float(input("Điểm Toán mới: "))
                sv["diem_ly"] = float(input("Điểm Lý mới: "))
                sv["diem_hoa"] = float(input("Điểm Hóa mới: "))

            except ValueError:
                print("Điểm không hợp lệ!")
                return

            sv["diem_tb"] = tinh_diem_tb(sv["diem_toan"], sv["diem_ly"], sv["diem_hoa"])

            sv["xep_loai"] = xep_loai(sv["diem_tb"])

            save_data()
            print("Cập nhật thành công!")
            return

    print("Không tìm thấy sinh viên!")


# ==========================
# XÓA SINH VIÊN
# ==========================
def xoa_sinh_vien():
    ma_sv = input("Nhập mã sinh viên cần xóa: ")

    for sv in students:
        if sv["id"] == ma_sv:

            xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ")

            if xac_nhan.lower() == "y":
                students.remove(sv)
                save_data()
                print("Đã xóa sinh viên!")

            return

    print("Không tìm thấy sinh viên!")


# ==========================
# TÌM KIẾM
# ==========================
def tim_kiem_sinh_vien():
    tu_khoa = input("Nhập tên hoặc mã sinh viên: ").lower()

    ket_qua = []

    for sv in students:
        if tu_khoa in sv["ten"].lower() or tu_khoa == sv["id"].lower():
            ket_qua.append(sv)

    if not ket_qua:
        print("Không tìm thấy!")
        return

    for sv in ket_qua:
        print(sv)


# ==========================
# SẮP XẾP
# ==========================
def sap_xep_sinh_vien():
    print("\n1. Điểm TB giảm dần")
    print("2. Tên tăng dần")

    lua_chon = input("Chọn: ")

    if lua_chon == "1":
        students.sort(key=lambda sv: sv["diem_tb"], reverse=True)

    elif lua_chon == "2":
        students.sort(key=lambda sv: sv["ten"].lower())

    else:
        print("Lựa chọn không hợp lệ!")
        return

    save_data()
    print("Sắp xếp thành công!")


# ==========================
# THỐNG KÊ
# ==========================
def thong_ke():
    gioi = 0
    kha = 0
    trung_binh = 0
    yeu = 0

    for sv in students:
        if sv["xep_loai"] == "Giỏi":
            gioi += 1

        elif sv["xep_loai"] == "Khá":
            kha += 1

        elif sv["xep_loai"] == "Trung Bình":
            trung_binh += 1

        else:
            yeu += 1

    print("\nTHỐNG KÊ")
    print("Giỏi:", gioi)
    print("Khá:", kha)
    print("Trung Bình:", trung_binh)
    print("Yếu:", yeu)


# ==========================
# CAO NHẤT / THẤP NHẤT
# ==========================
def liet_ke_cao_thap():
    if not students:
        print("Danh sách trống!")
        return

    max_tb = max(students, key=lambda sv: sv["diem_tb"])["diem_tb"]
    min_tb = min(students, key=lambda sv: sv["diem_tb"])["diem_tb"]

    print("\nSINH VIÊN ĐIỂM CAO NHẤT")

    for sv in students:
        if sv["diem_tb"] == max_tb:
            print(sv["id"], sv["ten"], sv["diem_tb"])

    print("\nSINH VIÊN ĐIỂM THẤP NHẤT")

    for sv in students:
        if sv["diem_tb"] == min_tb:
            print(sv["id"], sv["ten"], sv["diem_tb"])


# ==========================
# PHÂN LOẠI HỌC LỰC
# ==========================
def phan_loai_hoc_luc():
    if not students:
        print("Danh sách trống!")
        return

    print("\nPHÂN LOẠI HỌC LỰC")

    for sv in students:
        print(f"{sv['id']} - " f"{sv['ten']} - " f"{sv['xep_loai']}")


# ==========================
# MENU
# ==========================
students = load_data()

while True:
    print("\n")
    print("=" * 40)
    print("QUẢN LÝ SINH VIÊN")
    print("=" * 40)
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật thông tin sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB")
    print("8. Liệt kê SV điểm cao nhất/thấp nhất")
    print("9. Phân loại học lực")
    print("10. Thoát")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        hien_thi_danh_sach()

    elif choice == "2":
        them_sinh_vien()

    elif choice == "3":
        cap_nhat_sinh_vien()

    elif choice == "4":
        xoa_sinh_vien()

    elif choice == "5":
        tim_kiem_sinh_vien()

    elif choice == "6":
        sap_xep_sinh_vien()

    elif choice == "7":
        thong_ke()

    elif choice == "8":
        liet_ke_cao_thap()

    elif choice == "9":
        phan_loai_hoc_luc()

    elif choice == "10":
        print("Thoát chương trình...")
        break

    else:
        print("Lựa chọn không hợp lệ!")
