video_account = ""
video_title = ""
video_description = ""
hashtag_list = []
while True:
    print("""
===== HỆ THỐNG KIỂM DUYỆT NỘI DUNG TIKTOK =====
1. Nhập dữ liệu và xem báo cáo
2. Chuẩn hóa tên tài khoản TikTok
3. Kiểm tra hashtag hợp lệ
4. Tìm kiếm và thay thế từ khóa
5. Thoát chương trình
""")
    choice = input("Nhập lựa chọn của bạn: ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)
    if choice == 1:
        video_account = input("Nhập tên tài khoản: ").strip()
        if video_account == "":
            print("Tên tài khoản không được rỗng")
            continue
        video_title = input("Nhập tiêu đề video: ").strip().title()
        video_description = input("Nhập mô tả video: ").strip()
        if video_description == "":
            print("Mô tả video không được rỗng")
            continue
        raw_hashtags = input("Nhập hashtag cách nhau bởi dấu phẩy: ").strip()
        hashtag_list = []
        hashtags = raw_hashtags.split(",")
        for hashtag in hashtags:
            clean_hashtag = hashtag.strip()
            if clean_hashtag != "":
                hashtag_list.append(clean_hashtag)
        print("===== BÁO CÁO VIDEO =====")
        print("Tài khoản:", video_account)
        print("Tiêu đề:", video_title)
        print("Mô tả:", video_description)
        print("Độ dài mô tả:", len(video_description))
        print("Số lượng từ:", len(video_description.split()))
        print("Danh sách hashtag:", hashtag_list)
        print("Số lượng hashtag:", len(hashtag_list))
        print("Mô tả chữ thường:", video_description.lower())
        print("Mô tả chữ hoa:", video_description.upper())
    elif choice == 2:
        raw_account = input("Nhập tên tài khoản TikTok: ").strip()
        if raw_account == "":
            print("Tên tài khoản không được rỗng")
            continue
        normalized_account = "@" + raw_account.lower()
        print("Tài khoản ban đầu:", raw_account)
        print("Tài khoản chuẩn hóa:", normalized_account)
    elif choice == 3:
        hashtag = input("Nhập hashtag cần kiểm tra: ").strip()
        if hashtag == "":
            print("Hashtag không được rỗng")
        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")
        elif len(hashtag) < 2:
            print("Hashtag quá ngắn")
        else:
            is_valid = True
            for char in hashtag[1:]:
                if not (char.isalnum() or char == "_"):
                    is_valid = False
                    break
            if is_valid:
                print("Hashtag hợp lệ")
                hashtag_list.append(hashtag)
                print("Danh sách hashtag hiện tại:", hashtag_list)
            else:
                print("Hashtag chứa ký tự không hợp lệ")
    elif choice == 4:
        if video_description == "":
            print("Chưa có mô tả video để xử lý")
            continue
        old_keyword = input("Nhập từ khóa cần tìm: ").strip()
        new_keyword = input("Nhập từ khóa thay thế: ").strip()
        if old_keyword in video_description:
            count_keyword = video_description.count(old_keyword)
            updated_description = video_description.replace(old_keyword, new_keyword)
            print("Mô tả sau khi thay thế:")
            print(updated_description)
            print("Số lần xuất hiện:", count_keyword)
            video_description = updated_description
        else:
            print("Không tìm thấy từ khóa cần tìm")

    elif choice == 5:
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ")