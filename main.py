import json

# doc file data.json vao list
def load_data():
    global player_list
    f = open("data.json", "r", encoding="utf-8")
    player_list = json.load(f)
    f.close()

# luu list xuong file
def save_data():
    f = open("data.json", "w", encoding="utf-8")
    json.dump(player_list, f, ensure_ascii=False, indent=4)
    f.close()

# tinh diem va danh hieu
def calc_score(goals, assists):
    score = goals * 2 + assists
    if score > 40:
        title = "Vàng"
    elif score > 20:
        title = "Bạc"
    else:
        title = "Đồng"
    return score, title

# khoi tao list rong
player_list = []

# ===================== CHUC NANG 1 =====================
def show_list():
    load_data()
    print("=" * 70)
    print("DANH SÁCH CẦU THỦ")
    print("=" * 70)
    print(f"{'Mã CT':<8} {'Tên':<20} {'Số trận':>8} {'Bàn thắng':>10} {'Kiến tạo':>9} {'Điểm':>6} {'Danh hiệu':>10}")
    print("-" * 70)
    for p in player_list:
        print(f"{p['ma_ct']:<8} {p['ten']:<20} {p['so_tran']:>8} {p['ban_thang']:>10} {p['kien_tao']:>9} {p['diem_thanh_tich']:>6} {p['danh_hieu']:>10}")
    print("-" * 70)
    print(f"Tổng cộng: {len(player_list)} cầu thủ")

# ===================== CHUC NANG 2 =====================
def add_player():
    print("=" * 40)
    print("THÊM MỚI CẦU THỦ")
    print("=" * 40)

    code = input("Nhập mã cầu thủ: ")

    # kiem tra ma trung
    is_duplicate = False
    for p in player_list:
        if p["ma_ct"] == code:
            is_duplicate = True
            break
    if is_duplicate == True:
        print("Mã đã tồn tại, thử lại!")
        return

    name = input("Nhập tên: ")

    # nhap so tran
    matches = int(input("Nhập số trận: "))
    if matches < 0:
        print("Số trận phải >= 0")
        return

    goals = int(input("Nhập bàn thắng: "))
    if goals < 0:
        print("Bàn thắng phải >= 0")
        return

    assists = int(input("Nhập kiến tạo: "))
    if assists < 0:
        print("Kiến tạo phải >= 0")
        return

    # tinh diem va danh hieu
    score, title = calc_score(goals, assists)

    # tao dict cau thu moi
    new_player = {
        "ma_ct": code,
        "ten": name,
        "so_tran": matches,
        "ban_thang": goals,
        "kien_tao": assists,
        "diem_thanh_tich": score,
        "danh_hieu": title
    }

    player_list.append(new_player)
    save_data()
    print(f"Đã thêm thành công! Điểm: {score}, Danh hiệu: {title}")

# ===================== CHUC NANG 3 =====================
def update_player():
    print("=" * 40)
    print("CẬP NHẬT CẦU THỦ")
    print("=" * 40)

    code = input("Nhập mã cầu thủ cần cập nhật: ")

    # tim cau thu trong list
    index = -1
    for i in range(len(player_list)):
        if player_list[i]["ma_ct"] == code:
            index = i
            break

    if index == -1:
        print("Không tìm thấy cầu thủ!")
        return

    p = player_list[index]
    print(f"Tìm thấy: {p['ten']} - Bàn thắng: {p['ban_thang']} - Kiến tạo: {p['kien_tao']}")

    new_goals = int(input("Nhập bàn thắng mới: "))
    new_assists = int(input("Nhập kiến tạo mới: "))

    if new_goals < 0 or new_assists < 0:
        print("Giá trị không hợp lệ!")
        return

    # cap nhat lai
    player_list[index]["ban_thang"] = new_goals
    player_list[index]["kien_tao"] = new_assists

    new_score, new_title = calc_score(new_goals, new_assists)
    player_list[index]["diem_thanh_tich"] = new_score
    player_list[index]["danh_hieu"] = new_title

    save_data()
    print(f"Cập nhật xong! Điểm mới: {new_score}, Danh hiệu: {new_title}")

# ===================== CHUC NANG 4 =====================
def delete_player():
    print("=" * 40)
    print("XÓA CẦU THỦ")
    print("=" * 40)

    code = input("Nhập mã cầu thủ cần xóa: ")

    index = -1
    for i in range(len(player_list)):
        if player_list[i]["ma_ct"] == code:
            index = i
            break

    if index == -1:
        print("Không tìm thấy!")
        return

    print(f"Tìm thấy: {player_list[index]['ten']}")
    confirm = input("Bạn có chắc muốn xóa? (y/n): ")

    if confirm == "y":
        player_list.pop(index)
        save_data()
        print("Đã xóa thành công!")
    else:
        print("Hủy xóa.")

# ===================== CHUC NANG 5 =====================
def search_player():
    print("=" * 40)
    print("TÌM KIẾM CẦU THỦ")
    print("=" * 40)
    print("1. Tìm theo tên")
    print("2. Tìm theo mã")
    search_type = input("Chọn: ")

    if search_type == "1":
        keyword = input("Nhập tên cần tìm: ")
        results = []
        for p in player_list:
            # tim gan dung, chuyen het ve chu thuong de so sanh
            if keyword.lower() in p["ten"].lower():
                results.append(p)

        if len(results) == 0:
            print("Không có kết quả nào!")
        else:
            print(f"Tìm thấy {len(results)} cầu thủ:")
            for p in results:
                print(f"  {p['ma_ct']} - {p['ten']} - Điểm: {p['diem_thanh_tich']} - {p['danh_hieu']}")

    elif search_type == "2":
        code = input("Nhập mã cầu thủ: ")
        found = None
        for p in player_list:
            if p["ma_ct"] == code:
                found = p
                break

        if found == None:
            print("Không tìm thấy!")
        else:
            print(f"Mã: {found['ma_ct']}")
            print(f"Tên: {found['ten']}")
            print(f"Số trận: {found['so_tran']}")
            print(f"Bàn thắng: {found['ban_thang']}")
            print(f"Kiến tạo: {found['kien_tao']}")
            print(f"Điểm: {found['diem_thanh_tich']}")
            print(f"Danh hiệu: {found['danh_hieu']}")
    else:
        print("Chọn sai rồi!")

# ===================== CHUC NANG 6 =====================
def sort_list():
    print("=" * 40)
    print("SẮP XẾP")
    print("=" * 40)
    print("1. Sắp xếp theo điểm (giảm dần)")
    print("2. Sắp xếp theo bàn thắng (giảm dần)")
    sort_type = input("Chọn: ")

    if sort_type == "1":
        # dung bubble sort sap xep theo diem giam dan
        for i in range(len(player_list)):
            for j in range(i + 1, len(player_list)):
                if player_list[i]["diem_thanh_tich"] < player_list[j]["diem_thanh_tich"]:
                    # doi cho
                    temp = player_list[i]
                    player_list[i] = player_list[j]
                    player_list[j] = temp
        print("Đã sắp xếp theo điểm giảm dần:")

    elif sort_type == "2":
        # sap xep theo ban thang giam dan
        for i in range(len(player_list)):
            for j in range(i + 1, len(player_list)):
                if player_list[i]["ban_thang"] < player_list[j]["ban_thang"]:
                    temp = player_list[i]
                    player_list[i] = player_list[j]
                    player_list[j] = temp
        print("Đã sắp xếp theo bàn thắng giảm dần:")
    else:
        print("Chọn sai!")
        return

    # in ra sau khi sap xep
    for p in player_list:
        print(f"  {p['ten']} - Điểm: {p['diem_thanh_tich']} - Bàn thắng: {p['ban_thang']}")
    save_data()

# ===================== CHUC NANG 7 =====================
def stats_by_title():
    print("=" * 40)
    print("THỐNG KÊ DANH HIỆU")
    print("=" * 40)

    count_gold = 0
    count_silver = 0
    count_bronze = 0

    for p in player_list:
        if p["danh_hieu"] == "Vàng":
            count_gold = count_gold + 1
        elif p["danh_hieu"] == "Bạc":
            count_silver = count_silver + 1
        else:
            count_bronze = count_bronze + 1

    print(f"Vàng: {count_gold} cầu thủ")
    print(f"Bạc:  {count_silver} cầu thủ")
    print(f"Đồng: {count_bronze} cầu thủ")
    print()

    # in tung nhom
    print("--- Cầu thủ đạt Vàng ---")
    for p in player_list:
        if p["danh_hieu"] == "Vàng":
            print(f"  {p['ma_ct']} - {p['ten']} - Điểm: {p['diem_thanh_tich']}")

    print("--- Cầu thủ đạt Bạc ---")
    for p in player_list:
        if p["danh_hieu"] == "Bạc":
            print(f"  {p['ma_ct']} - {p['ten']} - Điểm: {p['diem_thanh_tich']}")

    print("--- Cầu thủ đạt Đồng ---")
    for p in player_list:
        if p["danh_hieu"] == "Đồng":
            print(f"  {p['ma_ct']} - {p['ten']} - Điểm: {p['diem_thanh_tich']}")

# ===================== CHUC NANG 8 =====================
def stats_count():
    print("=" * 40)
    print("THỐNG KÊ SỐ LƯỢNG THEO DANH HIỆU")
    print("=" * 40)

    count_gold = 0
    count_silver = 0
    count_bronze = 0

    for p in player_list:
        if p["danh_hieu"] == "Vàng":
            count_gold += 1
        elif p["danh_hieu"] == "Bạc":
            count_silver += 1
        else:
            count_bronze += 1

    total = len(player_list)
    print(f"Vàng : {count_gold}/{total} cầu thủ")
    print(f"Bạc  : {count_silver}/{total} cầu thủ")
    print(f"Đồng : {count_bronze}/{total} cầu thủ")

# ===================== CHUC NANG 9 =====================
def show_top_bottom():
    print("=" * 40)
    print("CẦU THỦ NHIỀU / ÍT DANH HIỆU NHẤT")
    print("=" * 40)

    if len(player_list) == 0:
        print("Danh sách trống!")
        return

    # quy doi danh hieu sang so de so sanh
    # Vàng = 3, Bạc = 2, Đồng = 1
    max_level = 0
    min_level = 99

    for p in player_list:
        if p["danh_hieu"] == "Vàng":
            level = 3
        elif p["danh_hieu"] == "Bạc":
            level = 2
        else:
            level = 1

        if level > max_level:
            max_level = level
        if level < min_level:
            min_level = level

    # chuyen so cap ve ten danh hieu
    if max_level == 3:
        top_title = "Vàng"
    elif max_level == 2:
        top_title = "Bạc"
    else:
        top_title = "Đồng"

    if min_level == 3:
        bottom_title = "Vàng"
    elif min_level == 2:
        bottom_title = "Bạc"
    else:
        bottom_title = "Đồng"

    print(f"Nhóm danh hiệu cao nhất: {top_title}")
    for p in player_list:
        if p["danh_hieu"] == top_title:
            print(f"  {p['ma_ct']} - {p['ten']}")

    print(f"Nhóm danh hiệu thấp nhất: {bottom_title}")
    for p in player_list:
        if p["danh_hieu"] == bottom_title:
            print(f"  {p['ma_ct']} - {p['ten']}")

# ===================== MAIN =====================
# doc du lieu truoc khi chay
load_data()

while True:
    print()
    print("==============================")
    print("  QUẢN LÝ CẦU THỦ BÓNG ĐÁ")
    print("==============================")
    print("1. Hiển thị danh sách")
    print("2. Thêm mới cầu thủ")
    print("3. Cập nhật cầu thủ")
    print("4. Xóa cầu thủ")
    print("5. Tìm kiếm cầu thủ")
    print("6. Sắp xếp")
    print("7. Thống kê danh hiệu")
    print("8. Thống kê số lượng")
    print("9. Nhiều / ít danh hiệu nhất")
    print("0. Thoát")
    print("==============================")

    choice = input("Chọn chức năng: ")

    match choice:
        case "1":
            show_list()
        case "2":
            add_player()
        case "3":
            update_player()
        case "4":
            delete_player()
        case "5":
            search_player()
        case "6":
            sort_list()
        case "7":
            stats_by_title()
        case "8":
            stats_count()
        case "9":
            show_top_bottom()
        case "0":
            print("Tạm biệt!")
            break
        case _:
            print("Chọn sai rồi, thử lại!")

    input("\nNhấn Enter để tiếp tục...")
