from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class BooksPage(BasePage):
    URL = "https://demoqa.com/books"
    BOOK_TITLE_XPATH = "//span[starts-with(@id, 'see-book-')]/a"

    def open(self):
        self._driver.get(self.URL)
        return self.wait_until_loaded()

    def is_loaded(self):
        return self._driver.find_elements(By.ID, "searchBox") != []

    def search(self, query):
        self._wait.until(lambda _: bool(self.book_titles()))
        search_box = self._driver.find_element(By.ID, "searchBox")
        search_box.clear()
        search_box.send_keys(query)

        def results_are_filtered(_):
            titles = self.book_titles()
            return bool(titles) and all(
                query.casefold() in title.casefold() for title in titles
            )

        self._wait.until(results_are_filtered)
        return self

    def book_titles(self):
        return [
            element.text
            for element in self._driver.find_elements(
                By.XPATH, self.BOOK_TITLE_XPATH
            )
        ]
