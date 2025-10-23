# 🛵 Tối ưu hóa Tuyến đường Giao hàng: Bài toán TSPTW

## Giới thiệu

Đây là repository chứa mã nguồn và báo cáo cho **Dự án 06: Bài toán người bán hàng lưu động với các khung thời gian (Travelling Salesman Problem with Time Windows - TSPTW)**, thực hiện trong học phần **Nguyên lý Tối ưu hóa (Fundamentals of Optimization - IT3052E)**.

| Chi tiết | Mô tả |
| :--- | :--- |
| **Trường** | [cite_start]School of Information and Communication Technology (SOICT) [cite: 3] |
| **Học phần** | [cite_start]Fundamentals of Optimization (IT3052E) [cite: 3] |
| **Học kỳ** | [cite_start]2024.2 (Tháng 2 - Tháng 6 năm 2025) [cite: 15] |
| **Giáo sư** | Ph.D. [cite_start]Phạm Quang Dũng [cite: 15] |
| **Đề tài** | [cite_start]Travelling Salesman Problem with Time Windows [cite: 4] |

### Thành viên Nhóm 15

* [cite_start]**Vũ Đức Duy** (202416686) [cite: 6, 7]
* [cite_start]**Phạm Hải Duy** (202400102) [cite: 8, 9]
* [cite_start]**Nguyễn Minh Dũng** (202416682) [cite: 10, 11]
* [cite_start]**Vũ Đỗ Minh Thảo** (202416752) [cite: 12, 13]

***

## 🎯 Mục tiêu Dự án

[cite_start]Bài toán tập trung vào việc tối ưu hóa tuyến đường giao hàng, nơi một nhân viên giao hàng bắt đầu từ kho (điểm 0) và cần giao hàng đến $N$ khách hàng[cite: 23].

[cite_start]**Mục tiêu:** Tính toán một tuyến đường giao hàng **tối thiểu hóa tổng thời gian di chuyển** [cite: 26] [cite_start]đồng thời đảm bảo rằng tất cả các lần giao hàng đều được thực hiện **trong khung thời gian tương ứng** của khách hàng[cite: 18, 26].

### Định nghĩa Bài toán

* [cite_start]Mỗi khách hàng $i$ có khung thời gian giao hàng từ $e(i)$ đến $l(i)$ và thời gian phục vụ là $d(i)$ đơn vị thời gian[cite: 23].
* [cite_start]Thời gian di chuyển giữa hai điểm $i$ và $j$ là $t(i, j)$[cite: 24].
* [cite_start]Giải pháp được biểu diễn dưới dạng một hoán vị $s[1], s[2], ..., s[N]$ của các chỉ số khách hàng[cite: 27].

***

## 🛠️ Các Phương pháp Triển khai

Dự án đã triển khai và so sánh ba kỹ thuật giải quyết bài toán:

### 1. Mixed Integer Programming (MIP) Model

[cite_start]Mô hình tối ưu chính xác sử dụng các biến nhị phân $x_{i,j}$ cho định tuyến và biến số thực $t_i$ cho thời gian đến[cite: 81, 82]. [cite_start]Mô hình này bao gồm các ràng buộc loại bỏ chu trình con (MTZ constraints)[cite: 93].

### 2. Constraint Programming (CP) Model

[cite_start]Mô hình tối ưu chính xác khác, thường linh hoạt hơn trong việc mô hình hóa các ràng buộc logic và thời gian[cite: 19, 57]. [cite_start]Sử dụng các biến $x_{i,j}$ và $t_i$ tương tự MIP[cite: 53, 55].

### 3. Heuristic Algorithm (Greedy + Local Search)

[cite_start]Phương pháp kết hợp nhằm cân bằng hiệu quả tính toán và chất lượng giải pháp[cite: 124, 138].

* [cite_start]**Greedy Algorithm:** Xây dựng tuyến đường ban đầu bằng cách chọn khách hàng tiếp theo dựa trên tiêu chí tối ưu cục bộ: **thời gian hoàn thành sớm nhất** tại điểm đến[cite: 104, 109]. [cite_start]Thuật toán này nhanh chóng tạo ra một giải pháp khả thi[cite: 114].
* [cite_start]**Local Search (Pairwise Swap):** Cải tiến tuyến đường ban đầu bằng cách lặp lại việc hoán đổi các cặp khách hàng[cite: 117]. [cite_start]Hoán đổi chỉ được chấp nhận nếu tuyến đường mới vẫn **khả thi** và có **tổng thời gian di chuyển thấp hơn**[cite: 119, 120].

***

## 📊 Kết quả và Phân tích

[cite_start]Kết quả thực nghiệm cho thấy phương pháp heuristic vượt trội so với cả hai mô hình tối ưu chính xác về **hiệu quả tính toán** và **chất lượng giải pháp** trong bộ dữ liệu Hustack[cite: 20, 183].

### 1. So sánh Tốc độ (Runtime)



* [cite_start]**Heuristic (Greedy):** Luôn có thời gian chạy nhanh nhất và khả năng mở rộng tốt nhất, đặc biệt với các bài toán quy mô lớn ($N$ lên đến 1000)[cite: 183, 482].
* [cite_start]**MIP và CP:** Thời gian tính toán tăng nhanh chóng khi $N$ tăng, trở nên tốn kém về mặt tính toán cho các trường hợp lớn[cite: 129, 481].
    * [cite_start]*Ví dụ (Data Hustack):* Tại $N=1000$, Heuristic mất khoảng **53.2s**, trong khi MIP mất **63.5s** và CP mất **54.8s**[cite: 177, 186].

### 2. So sánh Chất lượng Giải pháp (Solution Quality)

#### Dữ liệu Hustack (Time Windows ít chặt chẽ)

* [cite_start]Cả ba phương pháp đều tạo ra các giá trị giải pháp tối ưu hoặc gần tối ưu **giống nhau** cho mọi kích thước $N$[cite: 180].

#### Dữ liệu Tự động tạo (Time Windows chặt chẽ hơn)

* [cite_start]**$N \le 250$:** MIP và CP Model tìm thấy giải pháp chính xác, trong khi Heuristic bắt đầu cho ra giải pháp kém chất lượng hơn (giá trị mục tiêu cao hơn)[cite: 398].
* [cite_start]**$N > 300$:** Các mô hình MIP và CP thất bại (ghi nhận 'err') do phức tạp tính toán hoặc giới hạn thời gian, trong khi Heuristic vẫn tạo ra các giải pháp khả thi [cite: 305-392, 399].



* [cite_start]**Phân tích Lỗi tương đối (Relative Error):** Đối với các trường hợp khó hơn, lỗi tương đối giữa Heuristic và CP Model cho thấy sự dao động cao, đặc biệt có xu hướng tăng sau $N=250$, cho thấy độ chính xác của Heuristic giảm khi quy mô bài toán tăng[cite: 477, 479].

***

## 💡 Hạn chế và Hướng Nghiên cứu Tương lai

### Hạn chế của Phương pháp

| Phương pháp | Hạn chế |
| :--- | :--- |
| **Heuristic** | [cite_start]Không đảm bảo tính tối ưu; có thể mắc kẹt trong cực tiểu cục bộ; hiệu suất (chất lượng) giải pháp suy giảm khi $N$ tăng[cite: 549, 550, 551]. |
| **CP / MIP** | [cite_start]Thời gian giải tăng nhanh theo kích thước bài toán; kém linh hoạt hơn CP trong một số ràng buộc logic phức tạp[cite: 553, 556, 557]. |

### Hướng Nghiên cứu Tương lai

* [cite_start]**Cải tiến Heuristic:** Tích hợp các metaheuristic tiên tiến hơn như **Simulated Annealing** hoặc **Tabu Search** để khắc phục cực tiểu cục bộ[cite: 559].
* [cite_start]**Kết hợp Phương pháp:** Phát triển các cách tiếp cận lai (hybrid) giữa CP/MIP và Heuristic để cân bằng tốc độ và độ chính xác[cite: 560].
* [cite_start]**Tối ưu hóa ACO:** Tiến hành phân tích sâu hơn và tinh chỉnh tham số cho thuật toán **Ant Colony Optimization (ACO)**, một hướng đi tiềm năng cho các bài toán tối ưu hóa phức tạp[cite: 564, 597].
