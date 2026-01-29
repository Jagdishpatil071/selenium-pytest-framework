# tests/test_login.py
import pytest

def test_search_and_add_to_cart(home_page, driver):
    # driver fixture already navigated to amazon.com in conftest
    home_page.access_website()
    home_page.search_product("laptop")
    # assert search results page contains something (simple example)
    assert "laptop" in driver.title.lower() or "laptop" in driver.page_source.lower()

def test_add_specific_product_to_cart(home_page, driver):
    home_page.access_website()
    home_page.search_product("Logitech mouse")
    # replace with exact product name visible on page
    home_page.add_product_to_cart("Logitech M185 Wireless Optical Mouse")
    home_page.go_to_cart()
    assert "Cart" in driver.title or "cart" in driver.page_source.lower()
