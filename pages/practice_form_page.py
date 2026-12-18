from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class PracticeFormPage(BasePage):
    URL = "https://demoqa.com/automation-practice-form"

    def open(self):
        self._driver.get(self.URL)
        return self.wait_until_loaded()

    def is_loaded(self):
        return self._driver.find_elements(By.ID, "firstName") != []

    def fill_student_details(
        self,
        first_name,
        last_name,
        email,
        gender,
        mobile,
        date_of_birth,
        subject,
        hobby,
        address,
        state,
        city,
    ):
        self._driver.find_element(By.ID, "firstName").send_keys(first_name)
        self._driver.find_element(By.ID, "lastName").send_keys(last_name)
        self._driver.find_element(By.ID, "userEmail").send_keys(email)
        self._driver.find_element(
            By.CSS_SELECTOR, f"label[for='gender-radio-{gender}']"
        ).click()
        self._driver.find_element(By.ID, "userNumber").send_keys(mobile)

        dob = self._driver.find_element(By.ID, "dateOfBirthInput")
        dob.send_keys(Keys.CONTROL, "a")
        dob.send_keys(date_of_birth)
        dob.send_keys(Keys.ENTER)

        subject_input = self._driver.find_element(By.ID, "subjectsInput")
        subject_input.send_keys(subject)
        subject_input.send_keys(Keys.ENTER)
        self._driver.find_element(
            By.CSS_SELECTOR, f"label[for='hobbies-checkbox-{hobby}']"
        ).click()
        self._driver.find_element(By.ID, "currentAddress").send_keys(address)

        state_input = self._driver.find_element(By.CSS_SELECTOR, "#state input")
        state_input.send_keys(state, Keys.ENTER)
        city_input = self._driver.find_element(By.CSS_SELECTOR, "#city input")
        city_input.send_keys(city, Keys.ENTER)
        return self

    def submit(self):
        button = self._driver.find_element(By.ID, "submit")
        self._driver.execute_script("arguments[0].click();", button)
        self._wait.until(
            EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg"))
        )
        return self

    def submission_summary(self):
        rows = self._driver.find_elements(By.CSS_SELECTOR, ".table-responsive tbody tr")
        return {
            cells[0].text: cells[1].text
            for row in rows
            if len(cells := row.find_elements(By.TAG_NAME, "td")) == 2
        }
