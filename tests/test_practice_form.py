import os
import unittest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.base_page import BasePage
from pages.practice_form_page import PracticeFormPage


class PracticeFormTest(unittest.TestCase):
    def setUp(self):
        options = Options()
        if os.getenv("HEADLESS", "").lower() in {"1", "true", "yes"}:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        self.driver = webdriver.Chrome(options=options)

    def tearDown(self):
        if hasattr(self, "driver"):
            self.driver.quit()

    def test_submit_student_details(self):
        # Use the abstraction type; the page's override is called polymorphically.
        page: BasePage = PracticeFormPage(self.driver).open()
        self.assertTrue(page.is_loaded())

        page.fill_student_details(
            first_name="Alex",
            last_name="Morgan",
            email="alex.morgan@example.com",
            gender="1",
            mobile="1234567890",
            date_of_birth="15 May 2000",
            subject="Maths",
            hobby="1",
            address="10 Example Street",
            state="NCR",
            city="Delhi",
        )
        page.submit()

        summary = page.submission_summary()
        self.assertEqual(summary["Student Name"], "Alex Morgan")
        self.assertEqual(summary["Student Email"], "alex.morgan@example.com")
        self.assertEqual(summary["Gender"], "Male")
        self.assertEqual(summary["Mobile"], "1234567890")
        self.assertEqual(summary["State and City"], "NCR Delhi")


if __name__ == "__main__":
    unittest.main()
