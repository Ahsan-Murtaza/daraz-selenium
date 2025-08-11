import pytest
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.product_page import ProductPage

def test_free_shipping(driver):
    home = HomePage(driver)
    results = SearchResultsPage(driver)
    product = ProductPage(driver)

    home.search_item("electronics")
    results.apply_brand_filter()
    results.apply_price_filter(500, 5000)
    results.click_first_product()

    assert product.is_free_shipping_available(), "Free Shipping not available for the selected product!"
