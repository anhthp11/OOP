import os
import unittest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.books_page import BooksPage


class BooksTest(unittest.TestCase):
    def test_search_books_by_title(self):
        options = Options()
        if os.getenv("HEADLESS", "").lower() in {"1", "true", "yes"}:
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)
        self.addCleanup(driver.quit)

        titles = BooksPage(driver).open().search("Design").book_titles()
        self.assertTrue(titles, "Expected books matching 'Design'")
        self.assertTrue(
            all("design" in title.casefold() for title in titles),
            f"Search returned titles that do not contain 'Design': {titles}",
        )


if __name__ == "__main__":
    unittest.main()
