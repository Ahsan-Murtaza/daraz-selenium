# Daraz Selenium POM Assignment (Python)

## What is included
- Page Object Model structure with pages and tests:
  - pages/base_page.py
  - pages/home_page.py
  - pages/search_results_page.py
  - pages/product_page.py
  - tests/test_search_filters.py
  - tests/test_free_shipping.py
  - conftest.py (webdriver fixture using webdriver-manager)

## Requirements
- Python 3.8+
- Chrome browser installed

## Setup
```bash
pip install -r requirements.txt
```

## Run tests
```bash
pytest -v
```

## Notes & Troubleshooting
- The Daraz site updates frequently. Some locators (filters, brand checkboxes, price inputs) may need small tweaks.
- If ChromeDriver issues occur, ensure Chrome is updated or run with headless mode commented/uncommented in conftest.py.
- If filters are not applied automatically, try increasing sleep/wait times in `pages/search_results_page.py`.

## GitHub Push (example)
```bash
git init
git add .
git commit -m "Daraz Selenium POM assignment"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/daraz-selenium.git
git push -u origin main
```
