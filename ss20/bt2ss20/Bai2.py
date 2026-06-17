# Dữ liệu từ API: (Tên, Số trận, MMR)
data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

# Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
def calc_bonus(record):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for player in record:
        try:
            name = player[0]
            match_played = player[1]
            mmr = player[2]  # Lấy điểm MMR
        
            # Tính toán tiền thưởng
            rp_score = (match_played * 10) + (int(mmr) * 0.5)
            print("Tuyển thủ", name, "nhận được", rp_score, "RP")
        
        except IndexError:
            name = record[0] if len(player) > 0 else "Ẩn danh"
            print(f"Tuyển thủ {name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue

# Chạy hệ thống
calc_bonus(data)