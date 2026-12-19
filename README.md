# OOP - Selenium + Python

Test on [DemoQA Automation Practice Form](https://demoqa.com/automation-practice-form).

## OOP principles applied

- **Encapsulation:** `BasePage` stores the WebDriver and wait object in `_driver` and `_wait`, while `PracticeFormPage`, `LoginPage`, and `BooksPage` provide page-specific behaviors.
- **Abstraction:** `BasePage` is an abstract class that defines the `is_loaded()` interface and the shared `wait_until_loaded()` behavior.
- **Inheritance:** `PracticeFormPage`, `LoginPage`, and `BooksPage` all inherit common behaviors from `BasePage`.
- **Polymorphism:** Each page class implements `is_loaded()` to check for elements specific to that page. `wait_until_loaded()` calls the appropriate implementation based on the actual object at runtime.
