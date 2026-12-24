"""Đếm số cặp chuyến vượt nhau trên tuyến FUTA: hai giải pháp."""


def count_overtakes_v1(arrivals):
    """Số cặp (i < j) mà chuyến i (xuất bến trước) đến nơi muộn hơn chuyến j; không sửa arrivals."""
    dem = 0
    n = len(arrivals)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if arrivals[i] > arrivals[j]:
                dem += 1
    return dem



def tron_dem(trai, phai):
    """Trộn hai nửa đã xếp tăng, mỗi lần lấy bên phải thì đếm số phần tử bên trái còn lại lớn hơn nó."""
    ket_qua = []
    dem = 0
    i = j = 0
    while i < len(trai) and j < len(phai):
        if phai[j] < trai[i]:
            dem += len(trai) - i
            ket_qua.append(phai[j])
            j += 1
        else:
            ket_qua.append(trai[i])
            i += 1
    ket_qua.extend(trai[i:])
    ket_qua.extend(phai[j:])
    return ket_qua, dem


def dem_de_quy(arrivals):
    """Chia đôi đến khi còn một chuyến, trộn ngược lên và cộng số cặp vượt nhau tìm thấy ở mỗi lần trộn."""
    if len(arrivals) <= 1:
        return list(arrivals), 0
    giua = len(arrivals) // 2
    trai, cap_trai = dem_de_quy(arrivals[:giua])
    phai, cap_phai = dem_de_quy(arrivals[giua:])
    tron, cap_tron = tron_dem(trai, phai)
    return tron, cap_trai + cap_phai + cap_tron


def count_overtakes_v2(arrivals):
    """Như count_overtakes_v1 nhưng làm theo cách khác; không sửa arrivals."""
    return dem_de_quy(arrivals)[1]


def overtake_report(arrivals):
    """Dòng báo cáo cho list giờ đến theo thứ tự xuất bến, dùng giải pháp đã chọn."""
    n = len(arrivals)
    if n == 0:
        return "Không có chuyến"
    dem = count_overtakes_v2(arrivals)
    if dem == 0:
        return "Không có cặp chuyến nào vượt nhau"
    return f"Số cặp chuyến vượt nhau: {dem} trên {n * (n - 1) // 2} cặp"


if __name__ == "__main__":
    arrivals = ["11:40", "12:05", "11:55", "12:30", "12:05", "11:50"]
    print(count_overtakes_v1(arrivals), count_overtakes_v2(arrivals), "|", overtake_report(arrivals))
    print(overtake_report(["11:40", "12:05", "12:05", "13:00"]))
    print(overtake_report(["13:00", "12:00", "11:00"]))
    print(overtake_report([]), "|", overtake_report(["09:00"]))
    print("Dữ liệu gốc:", arrivals)
