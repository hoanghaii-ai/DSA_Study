# DSA Study Hub

Trang web ôn tập môn **Cấu trúc dữ liệu và Giải thuật** theo lộ trình Tuần 2 – Tuần 15, gồm **5 phần**:
1. **Tổng quan:** Trình bày lý thuyết trọng tâm, cách làm dạng bài và giải thích chi tiết từng tuần (Tuần 2–15), có nút đánh dấu tiến độ đã học.
2. **Ôn tập Trắc nghiệm:** 70 câu (50 một đáp án + 20 nhiều đáp án), chế độ Luyện tập & Thi thử có bấm giờ.
3. **Ôn tập Code (C / C++):** 16 bài thuật toán cốt lõi có **Gợi ý cách làm đóng/mở**, lời giải mẫu C++ 17, và trình chấm tự động qua `gcc` / `g++`.
4. **Mô phỏng trực quan:** 7 mô hình tương tác (Sắp xếp, Tìm kiếm, Tháp Hà Nội, Stack/Queue/DSLK, Cây BST, Bảng băm, Đồ thị BFS/DFS).
5. **Tóm tắt kiến thức:** Ghi chú nhanh và bảng độ phức tạp của cả 14 tuần.

> **Tự động lưu quá trình học:** Mọi tiến độ (tuần đã đánh dấu học xong, đáp án trắc nghiệm, bài code đã AC, bản nháp code C/C++, tab và bộ lọc đang xem, giao diện Sáng/Tối) đều được tự động lưu vào `localStorage` trên trình duyệt khi bạn thoát ra và mở lại.

---

## Lộ trình học khuyến nghị (Tuần 2 – Tuần 15)

Với **mỗi tuần**, hãy học theo đúng chu trình 4 bước:
1. **Đọc tab `Tổng quan`** → hiểu lý thuyết, cách phân tích và bước giải bài toán, bấm **Đánh dấu đã học**.
2. **Mở tab `Mô phỏng`** (nếu tuần có mô hình) → tự chạy từng bước để nắm trực quan luồng thuật toán.
3. **Làm tab `Ôn tập Trắc nghiệm`** lọc đúng tuần đó → nắm chắc câu lý thuyết và câu nhiều đáp án (dễ bẫy).
4. **Code trong tab `Ôn tập Code` (C/C++)** → tự làm trước, bí mới mở **Gợi ý cách làm**, nộp bài đến khi đạt `AC`.

### Giai đoạn 1 — Tư duy thuật toán & Tối ưu (Tuần 2 – Tuần 6)
| Tuần | Chủ đề | Mục tiêu cần nắm | Bài thực hành |
|---|---|---|---|
| **Tuần 2** | Đệ quy & Đệ quy có nhớ | Bước cơ sở, bước đệ quy, cây gọi đệ quy, khử bài toán con trùng lặp | Tháp Hà Nội |
| **Tuần 3** | Đệ quy quay lui | Sơ đồ `Try(k)`, cập nhật & khôi phục cấu trúc đánh dấu `D` | Liệt kê hoán vị |
| **Tuần 4** | Nhánh và cận | Đánh giá cận dưới/trên, công thức cắt tỉa `g ≥ f*` trong TSP | Người du lịch (TSP) |
| **Tuần 5** | Tham lam & Chia để trị | Chọn tham lam tối ưu (`b_i` nhỏ nhất), chia bài toán độc lập, tính nhanh `aⁿ` | Tập đoạn con không giao nhau |
| **Tuần 6** | Quy hoạch động (DP) | Bài toán con chồng chéo, công thức truy hồi Kadane & LCS | Maximum Subarray, LCS |

### Giai đoạn 2 — Cấu trúc dữ liệu tuyến tính & Cây cơ bản (Tuần 7 – Tuần 9)
| Tuần | Chủ đề | Mục tiêu cần nắm | Bài thực hành |
|---|---|---|---|
| **Tuần 7** | Danh sách liên kết đơn | Con trỏ `next`, chèn đầu O(1), chèn cuối/xóa O(n), đảo ngược 3 con trỏ | Mô phỏng DSLK đơn |
| **Tuần 8** | Ngăn xếp & Hàng đợi | Nguyên tắc LIFO/FIFO, Queue 2 con trỏ `first/last`, BFS thoát mê cung | Dãy ngoặc cân xứng, Thoát mê cung |
| **Tuần 9** | Cây & Cây nhị phân | Quy ước height/depth 1-based, cây đầy đủ/hoàn chỉnh, 3 phép duyệt | Duyệt Pre/In/Post |

### Giai đoạn 3 — Sắp xếp, Tìm kiếm, Cây cân bằng & Băm (Tuần 10 – Tuần 13)
| Tuần | Chủ đề | Mục tiêu cần nắm | Bài thực hành |
|---|---|---|---|
| **Tuần 10** | Sắp xếp | So sánh 6 thuật toán (Best/Avg/Worst, tại chỗ, ổn định, Build-Max-Heap O(n)) | Merge / Quick / Heap Sort |
| **Tuần 11** | Tìm kiếm & BST | Binary Search tránh tràn số, Successor/Predecessor, xóa nút 2 con | Thao tác BST |
| **Tuần 12** | Cây đỏ-đen (RB-Tree) | 5 tính chất đỏ-đen, tô màu & xoay khi `RB-INSERT` / `RB-DELETE` | Ôn trắc nghiệm & hiểu cơ chế |
| **Tuần 13** | Bảng băm (Hashing) | Chaining chèn đầu, Open Addressing (Linear, Quadratic, Double Hashing) | Bảng băm Dò tuyến tính |

### Giai đoạn 4 — Thuật toán đồ thị (Tuần 14 – Tuần 15)
| Tuần | Chủ đề | Mục tiêu cần nắm | Bài thực hành |
|---|---|---|---|
| **Tuần 14** | Đồ thị (Phần 1) | 3 biểu diễn, DFS/BFS (đánh dấu khi `push`), liên thông, đồ thị hai phía | Liên thông & Hai phía |
| **Tuần 15** | Đồ thị (Phần 2) | Kruskal + DSU (Path Compression, Union by Rank), Dijkstra + Min-Heap | Kruskal MST, Dijkstra |

### Giai đoạn Tổng ôn trước thi
- Chuyển sang tab **Ôn tập Trắc nghiệm → Chế độ Thi thử** (chọn 20 hoặc 35 câu) để làm bài bấm giờ.
- Lọc trạng thái **Làm sai (Cần ôn lại)** để khắc phục toàn bộ câu sai.
- Tự code lại các bài trọng tâm hay ra thi (Quay lui, DP, DSLK, BFS Mê cung, BST, Kruskal, Dijkstra) **không mở gợi ý**.

---

## Hướng dẫn chạy & chấm bài C / C++ (Dành cho mọi người dùng)

> Các phần **Tổng quan**, **Trắc nghiệm**, **Mô phỏng**, và **Tóm tắt kiến thức** dùng được ngay khi mở `index.html` (hoặc file `DSA_WEB_ÔN.html`). Riêng phần **Chấm bài C / C++** cần chạy `judge_server.py` đi kèm thư mục dự án.

### Bước 1: Cài đặt Python 3 và trình biên dịch C/C++ (chỉ làm 1 lần)
- **Windows:** Cài Python 3 và MinGW-w64 / MSYS2 (có `gcc`, `g++`), thêm thư mục `bin` vào biến môi trường `PATH`.
- **macOS:** Mở Terminal và chạy:
  ```bash
  xcode-select --install
  ```
- **Linux (Ubuntu/Debian):** Chạy:
  ```bash
  sudo apt install python3 build-essential
  ```

### Bước 2: Khởi động trình chấm cục bộ
Mở Terminal / Command Prompt **ngay tại thư mục `dsa-it3011-hub`**, sau đó chạy:
```bash
# macOS / Linux
python3 judge_server.py

# Windows
python judge_server.py
```

### Bước 3: Mở trang web và nộp bài
1. Truy cập trình duyệt: `http://127.0.0.1:8765`
2. Kiểm tra đèn trạng thái góc trên phải hiển thị màu xanh **`Server OK (C/C++)`**.
3. Vào tab **Ôn tập Code**, chọn **C++ 17** hoặc **C 11**, viết code và bấm **Chạy thử** hoặc **Nộp bài**.
4. Giữ Terminal mở trong khi dùng (nhấn `Ctrl + C` để tắt).

---
