from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from .base_page import BasePage

class HomePage(BasePage):
    SEARCH_BAR = (By.NAME, "q")

    def search_item(self, item):
        # enter text and press ENTER to trigger search (more robust than relying on button locators)
        search = self.get_element(self.SEARCH_BAR)
        search.clear()
        search.send_keys(item + Keys.RETURN)
