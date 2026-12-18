import os
import unittest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from credentials import PASSWORD, USERNAME
from pages.login_page import LoginPage


class LoginTest(unittest.TestCase):
    def test_login(self):
        if not USERNAME or not PASSWORD:
            self.skipTest("Add credentials to credentials.py")

        options = Options()
        if os.getenv("HEADLESS", "").lower() in {"1", "true", "yes"}:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)
        self.addCleanup(driver.quit)

        login_page = LoginPage(driver).open().login(USERNAME, PASSWORD)

        self.assertEqual(login_page.logged_in_username(), USERNAME)


if __name__ == "__main__":
    unittest.main()
