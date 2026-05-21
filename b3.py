# input là nhập đầu vào xác định kiểu dữ liệu là int
so_luong_phong = int(input("Nhập số lượng phòng cần kiểm tra"))
if so_luong_phong < 0 :
    print("Số lượng phòng học không hợp lệ !")
else :
    # output là hiển thị kết quả 
    # duyệt từng phòng học 
    for i in range(1,so_luong_phong + 1) :
        print(f"Phòng học số {so_luong_phong}")
        so_hang_ghe = int(input("Nhập số lượng ghế: "))
        so_ghe = int(input("Nhập số ghế của mỗi hàng: "))

        if so_hang_ghe <= 0 or so_ghe <= 0 :
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        if so_hang_ghe > 10 or so_ghe > 10 :
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        # in ra kết quả 

        print("\n Sơ đồ chỗ ngồi:")
        for hang in range(so_hang_ghe) :
            print("*" * so_ghe)
