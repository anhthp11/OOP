from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://demoqa.com/login"

    def open(self):
        self._driver.get(self.URL)
        return self.wait_until_loaded()

    def is_loaded(self):
        return self._driver.find_elements(By.ID, "userName") != []

    def login(self, username, password):
        self._driver.find_element(By.ID, "userName").send_keys(username)
        self._driver.find_element(By.ID, "password").send_keys(password)
        self._driver.find_element(By.ID, "login").click()
        self._wait.until(
            EC.visibility_of_element_located((By.ID, "userName-value"))
        )
        return self

    def logged_in_username(self):
        return self._driver.find_element(By.ID, "userName-value").text
