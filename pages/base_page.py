from abc import ABC, abstractmethod

from selenium.webdriver.support.ui import WebDriverWait


class BasePage(ABC):
    """Shared page behavior; subclasses provide page-specific readiness checks."""

    def __init__(self, driver, timeout=10):
        self._driver = driver
        self._wait = WebDriverWait(driver, timeout)

    @abstractmethod
    def is_loaded(self):
        """Return whether the page's identifying element is visible."""

    def wait_until_loaded(self):
        if not self._wait.until(lambda _: self.is_loaded()):
            raise TimeoutError(f"{self.__class__.__name__} did not load")
        return self
