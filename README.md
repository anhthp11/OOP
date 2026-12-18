# DemoQA Practice Form - Selenium + Python

Project Selenium nhỏ để điền và xác nhận form
[DemoQA Automation Practice Form](https://demoqa.com/automation-practice-form).

## Yêu cầu

- Python 3.10+
- Google Chrome

## Cài đặt và chạy

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -v
```

Selenium Manager tự tìm/cài ChromeDriver phù hợp khi chạy. Để chạy không mở cửa sổ
Chrome, đặt biến môi trường `HEADLESS=1`:

```powershell
$env:HEADLESS = "1"
python -m unittest discover -v
```

Test đăng nhập và test tìm sách nằm trong hai file riêng. Cập nhật `USERNAME` và
`PASSWORD` trong file `credentials.py` ở thư mục gốc để chạy test đăng nhập.
File này được Git bỏ qua để thông tin đăng nhập không bị thêm vào repository.

```powershell
python -m unittest tests.test_login -v
python -m unittest tests.test_books -v
```

Khi chưa điền thông tin đăng nhập, test đăng nhập được đánh dấu skipped. Test
tìm sách có thể chạy độc lập mà không cần đăng nhập.

## Bốn nguyên lý OOP trong project

- **Đóng gói (Encapsulation):** `BasePage` giữ WebDriver và wait trong `_driver`
  và `_wait`; `PracticeFormPage`, `LoginPage` và `BooksPage` cung cấp các hành
  vi theo từng trang.  
- **Trừu tượng (Abstraction):** `BasePage` là lớp trừu tượng, định nghĩa giao
  diện `is_loaded()` và hành vi dùng chung `wait_until_loaded()`.
- **Kế thừa (Inheritance):** `PracticeFormPage`, `LoginPage` và `BooksPage` đều
  kế thừa các hành vi dùng chung từ `BasePage`.
- **Đa hình (Polymorphism):** Mỗi page class cài đặt `is_loaded()` để kiểm tra
  phần tử đặc trưng của trang đó; `wait_until_loaded()` gọi đúng phiên bản theo
  đối tượng thực tế lúc chạy.
