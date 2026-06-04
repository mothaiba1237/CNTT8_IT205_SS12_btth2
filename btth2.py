saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Mời bạn chọn chức năng (1-7): ")


    if choice == "1":

        if len(saving_accounts) == 0:
            print("Danh sách sổ tiết kiệm hiện đang trống")

        else:

            header = f"| {'STT':<4}| {'Mã sổ':<12}| {'Khách hàng':<26}| {'Số tiền gửi':<15}| {'Kỳ hạn':<8}| {'Lãi suất':<10}| {'Trạng thái':<10}|"

            print("DANH SÁCH SỔ TIẾT KIỆM")

            print("-" * len(header))
            print(header)
            print("-" * len(header))

            stt = 1

            for i in saving_accounts:

                print(f"| {stt:<4}| {i['account_id']:<12}| {i['customer_name']:<26}| {i['balance']:<15}| {i['term_months']:<8}| {i['interest_rate']:<10}| {i['status']:<10}|")

                stt += 1

            print("-" * len(header))

    elif choice == "2":

        account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        customer_name = input("Nhập tên khách hàng: ").strip()

        if customer_name == "":
            print("Tên khách hàng không được để trống!")
            continue

        balance = input("Nhập số tiền gửi: ")
        term_months = input("Nhập kỳ hạn gửi theo tháng: ")
        interest_rate = input("Nhập lãi suất năm: ")

        if not balance.isdigit() or not term_months.isdigit():
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ!")
            continue

        balance = int(balance)
        term_months = int(term_months)

        if balance <= 0 or term_months <= 0:
            print("Số tiền gửi hoặc kỳ hạn không hợp lệ!")
            continue

        if not interest_rate.replace(".", "", 1).isdigit():
            print("Lãi suất không hợp lệ!")
            continue

        interest_rate = float(interest_rate)

        if interest_rate <= 0:
            print("Lãi suất không hợp lệ!")
            continue

        found = False

        for i in saving_accounts:

            if i["account_id"] == account_id:
                found = True
                break

        if found:
            print("Mã sổ tiết kiệm đã tồn tại!")

        else:

            new_account = {
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": balance,
                "term_months": term_months,
                "interest_rate": interest_rate,
                "status": "active"
            }

            saving_accounts.append(new_account)

            print("Mở sổ tiết kiệm thành công.")

    elif choice == "3":

        account_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()

        found = False

        for i in saving_accounts:

            if i["account_id"] == account_id:

                found = True

                if i["status"] == "closed":
                    print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                    break

                customer_name = input("Nhập tên khách hàng mới: ").strip()

                if customer_name == "":
                    print("Tên khách hàng không được để trống!")
                    break

                balance = input("Nhập số tiền gửi mới: ")
                term_months = input("Nhập kỳ hạn mới theo tháng: ")
                interest_rate = input("Nhập lãi suất năm mới: ")

                if not balance.isdigit() or not term_months.isdigit():
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ!")
                    break

                balance = int(balance)
                term_months = int(term_months)

                if balance <= 0 or term_months <= 0:
                    print("Số tiền gửi hoặc kỳ hạn không hợp lệ!")
                    break

                if not interest_rate.replace(".", "", 1).isdigit():
                    print("Lãi suất không hợp lệ!")
                    break

                interest_rate = float(interest_rate)

                if interest_rate <= 0:
                    print("Lãi suất không hợp lệ!")
                    break

                i["customer_name"] = customer_name
                i["balance"] = balance
                i["term_months"] = term_months
                i["interest_rate"] = interest_rate

                print("Cập nhật thông tin thành công.")

                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")

    elif choice == "4":

        account_id = input("Nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()

        found = False

        for i in saving_accounts:

            if i["account_id"] == account_id:

                found = True

                i["status"] = "closed"

                print("Tất toán sổ tiết kiệm thành công.")

                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")

    elif choice == "5":

        account_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()

        found = False

        for i in saving_accounts:

            if i["account_id"] == account_id:

                found = True

                if i["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                    break

                interest = (
                    i["balance"]
                    * i["interest_rate"]
                    / 100
                    * i["term_months"]
                    / 12
                )

                total_money = i["balance"] + interest

                print(f"Tiền lãi dự kiến: {interest:,.0f}đ")
                print(f"Tổng tiền nhận khi đến hạn: {total_money:,.0f}đ")

                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")

    elif choice == "6":

        account_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()

        found = False

        for i in saving_accounts:

            if i["account_id"] == account_id:

                found = True

                if i["status"] == "closed":
                    print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                    break

                actual_months = input("Nhập số tháng thực gửi: ")

                if not actual_months.isdigit():
                    print("Số tháng thực gửi không hợp lệ!")
                    break

                actual_months = int(actual_months)

                if actual_months <= 0:
                    print("Số tháng thực gửi không hợp lệ!")
                    break

                if actual_months < i["term_months"]:

                    applied_rate = 0.5

                    print("Khách hàng rút trước hạn.")
                    print("Áp dụng lãi suất: 0.5%/năm")

                else:

                    applied_rate = i["interest_rate"]

                    print("Khách hàng đủ điều kiện hưởng lãi đúng hạn.")
                    print(f"Áp dụng lãi suất: {applied_rate}%/năm")

                interest = (
                    i["balance"]
                    * applied_rate
                    / 100
                    * actual_months
                    / 12
                )

                total_money = i["balance"] + interest

                print(f"Tiền lãi thực nhận: {interest:,.0f}đ")
                print(f"Tổng tiền thực nhận: {total_money:,.0f}đ")

                break

        if not found:
            print("Không tìm thấy mã sổ tiết kiệm!")

    elif choice == "7":

        print("Thoát chương trình.")
        break

    else:

        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")