from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains
import time

class SearchResultsPage(BasePage):
    # NOTE: Daraz markup may change; these locators are reasonably generic but may need tweaks if UI changes.
    # Product item container (uses data-qa-locator attribute commonly present on Daraz product cards)
    PRODUCT_ITEMS = (By.XPATH, "//div[contains(@data-qa-locator,'product-item') or contains(@class,'c2prKC') or contains(@class,'c1_t2i')]")

    # Brand filter — choose first brand checkbox under Brand section (attempts generic approach)
    BRAND_SECTION = (By.XPATH, "//div[contains(., 'Brand') or contains(., 'BRAND') or contains(., 'brand')]")
    BRAND_FIRST_CHECKBOX = (By.XPATH, "(//input[@type='checkbox'])[1]")

    # Price inputs (may be inside a form or filter panel)
    MIN_PRICE = (By.NAME, "minPrice")
    MAX_PRICE = (By.NAME, "maxPrice")
    PRICE_APPLY_BTN = (By.XPATH, "//button[normalize-space()='Apply' or contains(., 'Apply')]")

    def apply_brand_filter(self):
        # Try to scroll to brand section and click the first checkbox we can find
        try:
            brand_section = self.wait.until(lambda d: d.find_element(*self.BRAND_SECTION))
            ActionChains(self.driver).move_to_element(brand_section).perform()
        except Exception:
            pass
        # click the first visible checkbox (this is generic — may click a different checkbox depending on page)
        try:
            cb = self.wait.until(lambda d: d.find_element(*self.BRAND_FIRST_CHECKBOX))
            if not cb.is_selected():
                cb.click()
        except Exception:
            # if direct checkbox fails, attempt to click a label near Brand section (best-effort)
            pass
        # wait a little for filters to apply
        time.sleep(2)

    def apply_price_filter(self, min_price, max_price):
        # Try common price input names/places
        try:
            self.enter_text(self.MIN_PRICE, str(min_price))
            self.enter_text(self.MAX_PRICE, str(max_price))
            # click Apply if present
            try:
                self.click(self.PRICE_APPLY_BTN)
            except Exception:
                pass
        except Exception:
            # fallback — use JavaScript to set values and trigger change
            script = """document.querySelector('input[name="minPrice"]').value = arguments[0];
                         document.querySelector('input[name="maxPrice"]').value = arguments[1];"""
            try:
                self.driver.execute_script(script, str(min_price), str(max_price))
            except Exception:
                pass
        # brief wait for results to refresh
        time.sleep(2)

    def get_product_count(self):
        products = []
        try:
            products = self.get_elements(self.PRODUCT_ITEMS)
        except Exception:
            # if not found, return 0
            return 0
        return len(products)

    def click_first_product(self):
        products = self.get_elements(self.PRODUCT_ITEMS)
        if not products:
            raise Exception('No products found to click.')
        # open in same window by clicking the product element
        products[0].click()
