import pytest
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage

def test_product_count(driver):
    home = HomePage(driver)
    results = SearchResultsPage(driver)

    home.search_item("electronics")
    # apply brand & price filters (best-effort)
    results.apply_brand_filter()
    results.apply_price_filter(500, 5000)

    count = results.get_product_count()
    assert count > 0, f"No products found! Count: {count}"
