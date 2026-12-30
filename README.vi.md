# Qwerty Learner tiếng Việt

Bản sửa đổi từ [RealKai42/qwerty-learner](https://github.com/RealKai42/qwerty-learner) (commit 38c1fd9), giữ nguyên giấy phép GPL-3.0.

## Đã thay đổi

- Giao diện tiếng Việt, mặc định khi mở lần đầu. Vẫn đổi được sang tiếng Anh hoặc tiếng Trung trong Cài đặt - Giao diện.
- Nghĩa tiếng Việt cho các bộ từ tiếng Anh, xem `scripts/vi/README.md`.
- Bộ từ mặc định là Oxford 3000. Các bộ từ theo chương trình Trung Quốc được xếp xuống cuối.
- Bỏ phần thống kê truy cập gửi về trang gốc và các trang SEO tiếng Trung.

## Chưa có

- Câu ví dụ mới dịch cho 13.055 câu của bộ Oxford 3000 (các bộ khác dùng chung câu thì cũng có). Bài đọc mới dịch 26 bài dễ. Phần còn lại chỉ có tiếng Anh.
- Cụm từ trong mục "Cách dùng" chỉ có tiếng Anh.
- Một phần nhỏ từ và cụm từ chưa có nghĩa tiếng Việt, được ghi rõ là "(chưa có nghĩa tiếng Việt)".

## Chạy trên máy

Cài [Node.js](https://nodejs.org) bản LTS, rồi:

- Windows: nhấp đúp `chay.bat`
- Mac, Linux: `sh chay.sh`

Lần đầu cần mạng và mất vài phút để tải thư viện. Khi chạy xong, mở http://localhost:5173

## Đưa lên mạng

Vào https://vercel.com/new, chọn repo này rồi bấm Deploy. Cấu hình đã có sẵn trong `vercel.json`.
