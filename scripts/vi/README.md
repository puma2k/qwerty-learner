# Nghĩa tiếng Việt

`public/vi/dict.json` chứa nghĩa tiếng Việt dùng chung cho mọi bộ từ tiếng Anh. Tệp được tạo từ:

1. `overrides.txt`: nghĩa viết tay, ưu tiên cao nhất. Muốn sửa nghĩa một từ thì sửa ở đây. `oxford.txt` cũng là nghĩa viết tay, cho Oxford 3000 và TOEIC.
2. Từ điển Anh–Việt của Hồ Ngọc Đức (Free Vietnamese Dictionary Project, giấy phép GPL), tệp `anhviet109K.txt` lấy từ
   https://github.com/yenthanh132/avdict-database-sqlite-converter
3. WordNet 3.1 (Princeton University), lời giải nghĩa tiếng Anh cho từ mà hai nguồn trên không có. Lấy từ gói npm `wordnet-db`.

Tạo lại tệp:

```
python3 scripts/vi/build-dict.py <đường dẫn tới anhviet109K.txt> <thư mục dict của wordnet-db>
```

`public/vi/examples.json` là bản dịch câu ví dụ, theo câu tiếng Anh. `public/vi/articles.json` là bản dịch bài đọc, mỗi phần tử ứng với một câu
theo thứ tự trong `public/article-texts/`. Các bản dịch này do AI thực hiện.

Định dạng của `dict.json`: `"từ": "n:nghĩa|v:nghĩa"`. Tiền tố `~run|` nghĩa là lấy theo từ gốc "run", tiền tố `*` nghĩa là lời giải nghĩa bằng tiếng Anh,
khoá có `^` ở đầu phân biệt chữ hoa (`^China`).
