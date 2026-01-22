1. Cấu trúc Project 
project_name/
├── main.py # File thực thi chính
├── parser.py # Xử lý nhận và phân tích cú pháp (Parsing) Tag
├── api.py # REST API dựa trên FastAPI
├── db.py # Logic lưu trữ SQLite (nếu làm Bài tập tùy chọn)
├── tag_simulator.py # Simulator do ứng viên tự viết
├── requirements.txt # Danh sách các gói phụ thuộc (Dependencies)
└── README.md # Tài liệu này


2.  Thiết lập môi trường và phương pháp thực thi 

* Sử dụng python 3.14 
* Project dùng FastAPI + Uvicorn 
* Có sử dụng virual environment 

chạy project 

python -m venv venv => thiết lập môi trường ảo 
venv\Scripts\activate => kích hoạt môi trường ảo 
pip install -r requirements.txt => cài các thư viện 
python python tag_simulator.py => chạy tag Simulator
(mở terminal khác ) python main.py => chạy main.py
hệ thống sẽ chạy ở http://localhost:8000

APi :
- Health check : 
GET http://localhost:8000/health
- Đăng ký tag : 
POST http://localhost:8000/tags
- Lấy danh sách tag 
GET http://localhost:8000/tags
- Tra cứu tag theo ID 
GET http://localhost:8000/tag/{id}

( Chỉ những tag đã đăng ký mới được cập nhật trạng thái )

2.Giải thích phương thức giả lập (Simulation) Tag

Hệ thống sử dụng một Tag Simulator để giả lập dữ liệu CNT của các Tag trong môi trường không có thiết bị thật.

3. Mục tiêu của Simulator

- Mô phỏng việc Tag gửi dữ liệu CNT liên tục theo thời gian
 Tạo dữ liệu đầu vào giống thực tế để kiểm thử:

Parser (Bài 1)
REST API (Bài 2)

- File tag_simulator.py thực hiện các chức năng sau:

Khởi tạo danh sách Tag ID giả lập
Với mỗi Tag:
Theo chu kỳ thời gian (ví dụ: mỗi 1–2 giây), CNT có thể:
tăng lên để mô phỏng sự kiện mới
Mỗi lần phát sinh dữ liệu, simulator ghi một dòng log vào file tag.log

- Định dạng dữ liệu log
EVENT,tag_id,cnt,timestamp
ví dụ : 
DATA,fa451f0755d8,198,2026-01-22T14:00:59
- Vai trò trong hệ thống

tag_simulator.py chỉ chịu trách nhiệm sinh dữ liệu
parser.py đọc file tag.log theo thời gian thực và:
    Phát hiện CNT thay đổi
    Cập nhật trạng thái Tag trong bộ nhớ

api.py sử dụng trạng thái này để:
Trả về last_cnt
Trả về last_seen cho các API /tags và /tag/{id}

=> Nhờ cơ chế này, hệ thống mô phỏng được luồng dữ liệu gần giống thực tế mà không cần phần cứng Tag thật.

4. về phương pháp kiểm thử (Test) API
Hệ thống REST API được kiểm thử bằng  Postman sau khi server FastAPI được khởi động thành công tại http://localhost:8000.
  1. Đăng ký Tag
     POST /tags
     Body (JSON):
     {
        "id": "fa451f0755d8",
        "description": "Helmet Tag for worker A"
    }
  2. Lấy danh sách Tag đã đăng ký
     GET /tags
     Response mẫu:
     [
       {
        "id": "fa451f0755d8",
        "description": "Helmet Tag for worker A",
        "last_cnt": 6,
        "last_seen": "2026-01-22T14:02:12.456"
       }
     ]
   3. Tra cứu trạng thái 1 Tag
     GET /tag/fa451f0755d8
   4. Kiểm tra trạng thái hệ thống
     GET /health
     Response:
       {
         "status": "ok"
       }
Bài 3 : 
VẤN ĐỀ 1: Memory / RAM tràn
  Vì tag_log là một biến global dạng list, mỗi lần log đều được append vào và không có cơ chế xoá hoặc giới hạn kích thước.
  Khi hệ thống chạy lâu dài, số lượng bản ghi có thể lên tới hàng triệu, dẫn tới tiêu tốn bộ nhớ lớn và gây crash process.
Giải pháp 1 – Giới hạn kích thước
  from collections import deque
  tag_log = deque(maxlen=10000)
=> Giữ lại N log gần nhất, giúp bộ nhớ ổn định và có thể kiểm soát.
Giải pháp 2 – Ghi log ra ngoài
  •  File
  •  SQLite
  •  Kafka / Redis Stream 
  def log(tag_id, cnt, timestamp):
      with open("log.txt", "a") as f:
          f.write(f"{tag_id},{cnt},{timestamp}\n")
VẤN ĐỀ 2: Dữ liệu khó truy vấn & mở rộng
  Việc lưu log dưới dạng tuple (tag_id, cnt, timestamp) không có cấu trúc rõ ràng,
  dễ nhầm thứ tự các field và khó mở rộng khi cần thêm thông tin.
  Cải thiện – dùng cấu trúc rõ ràng
  from dataclasses import dataclass
  @dataclass
   class TagLog:
     tag_id: str
     cnt: int
     timestamp: str
Giúp code:
•	Dễ đọc
•	Dễ mở rộng
•	Dễ maintain



