from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def enter_text(self, locator, text, clear_first=True):
        elem = self.wait.until(EC.visibility_of_element_located(locator))
        if clear_first:
            elem.clear()
        elem.send_keys(text)

    def get_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def get_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))
