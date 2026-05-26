heart_rate = int(input("Nhập nhịp tim của bệnh nhân: "))

if heart_rate > 120:
    print("RED - Nguy kịch, cấp cứu ngay")
elif heart_rate > 100:
    print("YELLOW - Bất thường, cần theo dõi sát")
elif heart_rate < 60:
    print("BLUE - Nhịp tim chậm, cần kiểm tra thêm")
else:
    print("GREEN - Nhịp tim ổn định")

print("kiểm tra hoàn tất")

# Thực thi từ trên xuống dưới nếu if bị bỏ qua mới thực thi đến elif
# red bị bỏ qua vì if đã được thi trước đó rồi nên không thực thi đến elif nên xếp red lên if