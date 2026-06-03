# Bé Gấu Marketplace AI Upgrade v2

## Điểm mới
- Thanh toán chỉ còn 2 phương thức: Nhận hàng thanh toán và Chuyển khoản
- Tích hợp QR chuyển khoản trong trang checkout
- AI chat dùng OpenAI API key + dữ liệu sản phẩm từ MySQL
- Dashboard admin alert và chat admin-shop vẫn giữ nguyên

## Cấu hình .env
Tạo file `.env` từ `.env.example` rồi điền:

```env
SECRET_KEY=super-secret-key
DATABASE_URL=mysql+pymysql://root:123456@localhost/be_gau_db
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini
BANK_NAME=MB Bank
BANK_ACCOUNT_NAME=PHUNG TIEN DUNG
BANK_ACCOUNT_NUMBER=6688140105
BANK_TRANSFER_NOTE_PREFIX=BEGAU
PAYMENT_QR_IMAGE=uploads/payment_qr.jpg
```

## Chạy dự án
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python init_db.py
python seed_demo.py
python run.py
```

## MySQL
Vì schema đã thay đổi, nên nên xoá DB cũ và tạo lại:

```sql
DROP DATABASE IF EXISTS be_gau_db;
CREATE DATABASE be_gau_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

## OpenAI API
Chat tư vấn sẽ hoạt động tốt nhất khi bạn đã cấu hình `OPENAI_API_KEY`. Nếu key thiếu hoặc lỗi API, hệ thống vẫn có chế độ trả lời cơ bản để không làm hỏng luồng chat.

## Thanh toán chuyển khoản
- Khách chọn Chuyển khoản ở trang checkout
- Hệ thống hiển thị QR và thông tin tài khoản
- Sau khi tạo đơn, nội dung chuyển khoản nên là `BEGAU<ma_don>`
