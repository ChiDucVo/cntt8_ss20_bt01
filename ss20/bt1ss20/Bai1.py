# Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
data = [
    ("Faker", "10", "2", "8"),       # Tuyển thủ 1: Dữ liệu bình thường
    ("ShowMaker", "15", "0", "10"),  # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
    ("Chovy", "12", "ba", "5")       # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
]

# Hàm xử lý dồn cục, đặt tên biến kém
def calculate_kda(kills, deaths, assists):
    int_kills = int(kills)
    int_deaths = int(deaths)
    int_assists = int(assists)
    
    if int_deaths == 0:
        raise ZeroDivisionError
        
    return (int_kills + int_assists) / int_deaths


def display_kda_leaderboard(player_data_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_data_list:
        player_name = player_record[0]
        kills = player_record[1]
        deaths = player_record[2]
        assists = player_record[3]
        
        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda:.1f}")
            
        except ZeroDivisionError:
            print(f"Tuyển thủ {player_name}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            print(f"Tuyển thủ {player_name}: Lỗi dữ liệu không hợp lệ!")
            
    print("--- HOÀN TẤT ---")

# Chạy hệ thống
display_kda_leaderboard(data)