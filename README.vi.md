# Qwerty Learner tiếng Việt

Bản sửa đổi từ [RealKai42/qwerty-learner](https://github.com/RealKai42/qwerty-learner) (commit 38c1fd9), giữ nguyên giấy phép GPL-3.0.

## Đã thay đổi

- Giao diện tiếng Việt, mặc định khi mở lần đầu. Vẫn đổi được sang tiếng Anh hoặc tiếng Trung trong Cài đặt - Giao diện.
- Nghĩa tiếng Việt cho các bộ từ tiếng Anh, xem `scripts/vi/README.md`.
- Bộ từ mặc định là Oxford 3000. Các bộ từ theo chương trình Trung Quốc được xếp xuống cuối.
- Bỏ phần thống kê truy cập gửi về trang gốc và các trang SEO tiếng Trung.

## Chưa có

- Câu ví dụ, cụm từ và bài đọc chỉ có tiếng Anh, chưa có bản dịch tiếng Việt.
- Một phần nhỏ từ và cụm từ chưa có nghĩa tiếng Việt, được ghi rõ là "(chưa có nghĩa tiếng Việt)".
- Trang giới thiệu (`/about`) chỉ có tiếng Anh và tiếng Trung.

## Chạy trên máy

Cài [Node.js](https://nodejs.org) bản LTS, rồi:

- Windows: nhấp đúp `chay.bat`
- Mac, Linux: `sh chay.sh`

Lần đầu cần mạng và mất vài phút để tải thư viện. Khi chạy xong, mở http://localhost:5173

## Đưa lên mạng

Đẩy thư mục này lên GitHub, rồi nhập vào Vercel. Lệnh build là `yarn build`, thư mục kết quả là `build`.
