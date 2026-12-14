HOC_PHI = 100000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def dang_ky(ma_lop, ma_sv):
    lop_tim_thay = None
    for item in lop:
        if item["ma"] == ma_lop:
            lop_tim_thay = item
            break

    if lop_tim_thay is None:
        return False

    if len(lop_tim_thay["ds_sv"]) >= lop_tim_thay["si_so"]:
        return False

    if ma_sv in lop_tim_thay["ds_sv"]:
        return False

    lop_tim_thay["ds_sv"].append(ma_sv)
    return True

def xem_lop():
    tong_sv = 0
    for item in lop:
        so_sv_hien_tai = len(item["ds_sv"])
        tong_sv = tong_sv + so_sv_hien_tai
        print(f"{item['ma']} - {item['ten']}: {so_sv_hien_tai}/{item['si_so']}")
    tong_hoc_phi = tong_sv * HOC_PHI
    return tong_hoc_phi

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    obj_lop_cu = None
    obj_lop_moi = None

    for item in lop:
        if item["ma"] == lop_cu:
            obj_lop_cu = item
        if item["ma"] == lop_moi:
            obj_lop_moi = item

    # Kiểm tra tồn tại cả 2 lớp
    if obj_lop_cu is None or obj_lop_moi is None:
        return False

    # Kiểm tra sinh viên phải có trong lớp cũ
    if ma_sv not in obj_lop_cu["ds_sv"]:
        return False

    # Kiểm tra lớp mới chưa đầy và sinh viên chưa có trong lớp mới
    if len(obj_lop_moi["ds_sv"]) >= obj_lop_moi["si_so"]:
        return False
    if ma_sv in obj_lop_moi["ds_sv"]:
        return False

    # Thực hiện chuyển
    obj_lop_cu["ds_sv"].remove(ma_sv)
    obj_lop_moi["ds_sv"].append(ma_sv)
    return True

if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    dang_ky("L01", "SV01")
    print("Chuyển L01 -> L03:", chuyen_lop("SV01", "L01", "L03"))  # True
    print("Chuyển lại khi không có ở L01:", chuyen_lop("SV01", "L01", "L02"))  # False
    print("Tổng học phí:", xem_lop())