from selenium.webdriver.common.by import By
from .base_page import BasePage

class ProductPage(BasePage):
    # Attempt to find common 'Free Shipping' text labels
    FREE_SHIPPING_XPATHS = [
        "//span[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'free shipping')]", 
        "//div[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'free shipping')]"
    ]

    def is_free_shipping_available(self):
        for xp in self.FREE_SHIPPING_XPATHS:
            try:
                self.get_element((By.XPATH, xp))
                return True
            except Exception:
                continue
        return False
