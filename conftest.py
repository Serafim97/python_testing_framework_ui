from idlelib import browser

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def playwright_instance():
    """ start playwright once per test session"""
    with sync_playwright() as p:
        yield p  # provide playwright object to tests


@pytest.fixture(scope="session")
def browser(playwright_instance, request):
    """launch a browser instance for all tests"""
    # allo switching headed/headless via CLI
    headless = not request.config.getoption("--headed", False)
    browser = playwright_instance.chromium.launch(headless=headless)
    yield browser
    browser.close()


@pytest.fixture(scope="function")
def page(browser):
    """provide a fresh page for each test"""
    context = browser.new_context()
    page = context.new_page()
    page._last_url = None
    yield page
    context.close()


def pytest_addoption(parser):
    """add --headed CLI option"""
    parser.addoption("--headed", action="store_true", help="run tests in headed mode")
