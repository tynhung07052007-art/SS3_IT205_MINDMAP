# Mindmap – Vòng lặp cơ bản
# 1. Tư duy lặp (vì sao cần loop)
# Giúp tự động hóa thao tác lặp lại nhiều lần.
# Tránh code dư thừa, tăng hiệu quả.
# Ứng dụng: duyệt danh sách, xử lý dữ liệu, tính toán nhiều lần.
# Tư duy: “Thay vì viết 100 dòng giống nhau thì tự động nhớ dùng vòng lặp.”


# 2. Vòng lặp for và range()
# Cú pháp: for i in range(n):
# range() tạo dãy số (0 đến n-1).
# Dùng khi biết số lần lặp cụ thể.
# Ứng dụng: duyệt danh sách, in số, tính tổng.
# Ưu điểm: ngắn gọn, dễ đọc.


# 3. Vòng lặp while
# Cú pháp: while condition:
# Lặp khi điều kiện còn đúng.
# Dùng khi chưa biết trước số lần lặp.
# Ví dụ: nhập dữ liệu cho đến khi hợp lệ.
# Cẩn thận: dễ gây vòng lặp vô hạn nếu quên cập nhật điều kiện.


# 4. So sánh for vs while (rất quan trọng)
# for loop: số lần lặp xác định trước.
# while loop: số lần lặp phụ thuộc điều kiện.
# for → phù hợp duyệt danh sách, range.
# while → phù hợp kiểm tra điều kiện liên tục.
# Kinh nghiệm: chọn vòng lặp theo ngữ cảnh bài toán.


# 5. Lỗi thường gặp khi dùng loop
# Quên cập nhật biến điều kiện → vòng lặp vô hạn.
# Sai phạm vi range() → thiếu hoặc dư vòng lặp.
# Nhầm lẫn giữa break và continue.
# Lặp trên dữ liệu rỗng → không có kết quả.
# Giải pháp: debug, in giá trị biến trong vòng lặp để kiểm tra.
