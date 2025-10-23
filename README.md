# Tối ưu hóa Tuyến đường Giao hàng: Bài toán TSPTW

## Giới thiệu

Đây là repository chứa mã nguồn và báo cáo cho **Dự án 06: Bài toán người bán hàng lưu động với các khung thời gian (Travelling Salesman Problem with Time Windows - TSPTW)**, thực hiện trong học phần **Nguyên lý Tối ưu hóa (Fundamentals of Optimization - IT3052E)** tại Trường Công nghệ Thông tin và Truyền thông (SOICT), Đại học Bách Khoa Hà Nội.

| Chi tiết | Mô tả |
| :--- | :--- |
| **Trường** | School of Information and Communication Technology (SOICT) |
| **Học phần** | Fundamentals of Optimization (IT3052E) |
| **Học kỳ** | 2024.2 (Tháng 2 - Tháng 6 năm 2025) |
| **Giáo sư** | Ph.D. Phạm Quang Dũng |
| **Đề tài** | Travelling Salesman Problem with Time Windows |

### Thành viên Nhóm 15

* **Vũ Đức Duy** (202416686)
* **Phạm Hải Duy** (202400102)
* **Nguyễn Minh Dũng** (202416682)
* **Vũ Đỗ Minh Thảo** (202416752)

***

## 🎯 Mục tiêu Dự án

Bài toán tập trung vào việc tối ưu hóa tuyến đường giao hàng, nơi một nhân viên giao hàng bắt đầu từ kho (điểm 0) và cần giao hàng đến $N$ khách hàng.

**Mục tiêu:** Tính toán một tuyến đường giao hàng **tối thiểu hóa tổng thời gian di chuyển** đồng thời đảm bảo rằng tất cả các lần giao hàng đều được thực hiện **trong khung thời gian tương ứng** của khách hàng.

### Định nghĩa Bài toán

* Mỗi khách hàng $i$ có khung thời gian giao hàng từ $e(i)$ đến $l(i)$ và thời gian phục vụ là $d(i)$ đơn vị thời gian.
* Thời gian di chuyển giữa hai điểm $i$ và $j$ là $t(i, j)$.
* Giải pháp được biểu diễn dưới dạng một hoán vị $s[1], s[2], ..., s[N]$ của các chỉ số khách hàng.

***

## 🛠️ Các Phương pháp Triển khai

Dự án đã triển khai và so sánh ba kỹ thuật giải quyết bài toán:

### 1. Mixed Integer Programming (MIP) Model

Mô hình tối ưu chính xác sử dụng các biến nhị phân $x_{i,j}$ cho định tuyến và biến số thực $t_i$ cho thời gian đến. Mô hình này bao gồm các ràng buộc loại bỏ chu trình con (MTZ constraints).

* **Mục tiêu:** $\min\sum_{i=0}^{N}\sum_{j=0}^{N}c[i][j]\cdot x_{i,j}$ (Tối thiểu hóa tổng thời gian di chuyển).

### 2. Constraint Programming (CP) Model

Mô hình tối ưu chính xác khác, sử dụng các biến $x_{i,j}$ và $t_i$ tương tự MIP, thường linh hoạt hơn trong việc mô hình hóa các ràng buộc logic và thời gian.

* **Mục tiêu:** $\min\sum_{i=0}^{N}\sum_{j=0}^{N}c_{i,j}\cdot x_{i,j}$ (Tối thiểu hóa tổng chi phí di chuyển).

### 3. Heuristic Algorithm (Greedy + Local Search)

Phương pháp kết hợp nhằm cân bằng hiệu quả tính toán và chất lượng giải pháp, đặc biệt phù hợp cho các bài toán quy mô lớn.

* **Greedy Algorithm:** Xây dựng tuyến đường ban đầu bằng cách chọn khách hàng tiếp theo dựa trên tiêu chí tối ưu cục bộ: **thời gian hoàn thành sớm nhất** tại điểm đến.
* **Local Search (Pairwise Swap):** Cải tiến tuyến đường ban đầu bằng cách hoán đổi các cặp khách hàng, chỉ chấp nhận hoán đổi nếu tuyến đường mới vẫn **khả thi** và có **tổng thời gian di chuyển thấp hơn**.

***

## 📊 Kết quả và Phân tích

Dữ liệu được thu thập từ hai bộ dữ liệu: Hustack (ít chặt chẽ hơn) và Tự động tạo (chặt chẽ hơn).

### Tóm tắt Khả năng Mở rộng (Dữ liệu Tự động tạo)

| Kích thước N | MIP | CP Model | Heuristic |
| :---: | :---: | :---: | :---: |
| **N=200** | 598.07s | 68.21s | **2.39s** |
| **N=300** | err | 390.31s | **7.31s** |
| **N=1000** | err | err | **314.70s** |

> *Lưu ý: "err" chỉ ra rằng bộ giải tối ưu chính xác không thể tìm thấy giải pháp trong giới hạn thời gian hợp lý do phức tạp tính toán.*

### Nhận xét Chung

* **Thời gian Tính toán (Time(s)):** Heuristic (đường màu xanh lá cây) vượt trội về mặt tốc độ và khả năng mở rộng, duy trì thời gian chạy hợp lý ngay cả với $N=1000$.
* **Chất lượng Giải pháp (Sol):**
    * Đối với $N$ nhỏ (đến 200), MIP và CP Model tìm thấy giải pháp tối ưu, trong khi Heuristic bắt đầu cho ra giải pháp có chất lượng thấp hơn (giá trị mục tiêu cao hơn).
    * Đối với $N > 300$, các mô hình chính xác thất bại, trong khi Heuristic vẫn cung cấp giải pháp khả thi.

#### Biểu đồ So sánh Runtime (Dữ liệu Tự động tạo)

*Biểu đồ so sánh thời gian chạy của MIP, CP-SAT và Heuristic cho thấy sự tăng trưởng nhanh chóng của các mô hình chính xác.*

***

## 💡 Hạn chế và Hướng Nghiên cứu Tương lai

### Hạn chế của Phương pháp

* **Heuristic (Greedy + Local Search):** Không đảm bảo tính tối ưu; dễ mắc kẹt trong cực tiểu cục bộ; độ chính xác suy giảm khi $N$ tăng ($N > 250$).
* **CP / MIP:** Thời gian giải tăng nhanh theo cấp số mũ, dẫn đến không khả thi cho các bài toán quy mô lớn.

### Hướng Nghiên cứu Tương lai

* **Cải tiến Heuristic:** Tích hợp các metaheuristic tiên tiến như **Simulated Annealing** hoặc **Tabu Search** để cải thiện chất lượng giải pháp.
* **Tối ưu hóa ACO:** Tiến hành phân tích sâu hơn và tinh chỉnh tham số cho thuật toán **Ant Colony Optimization (ACO)**.
* **Phương pháp Lai (Hybrid):** Phát triển cách tiếp cận kết hợp giữa các mô hình chính xác và Heuristic để cân bằng tốc độ và độ chính xác.
