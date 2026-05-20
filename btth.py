while True:
    number_employee = int(input("Nhập số lượng nhân viên: "))

    for i in range(number_employee):
        name_employee = input(f"Nhập tên nhân viên thứ {i+1}: ")
        number_day = int(input(f"Nhập số ngày làm việc của nhân viên thứ {i+1}: "))

        if number_day < 20:
            messenger = "Cần cải thiện chuyên cần"
        else:
            messenger = "Nhân viên chuyên cần tốt"

        print(f"""\nNhân viên {i+1}
        Tên nhân viên: {name_employee}
        Số ngày đi làm: {number_day}
        Thông tin nhân viên:
        Tên: {name_employee}
        Số ngày làm việc: {number_day}
        {messenger}
        """)

    choice = input("Bạn có muốn tiếp tục chương trình không (y/n)? ").lower()
    if choice == "n":
        print("Chương trình kết thúc.")
        break
