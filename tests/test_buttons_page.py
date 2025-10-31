import pytest
from pages.buttons_page import ButtonsPage

@pytest.mark.ui
def test_double_click(page):
    buttons = ButtonsPage(page)
    buttons.open()
    buttons.double_click_button().dblclick()
    assert buttons.get_double_click_button_message() == "You have done a double click"

def test_right_click(page):
    buttons = ButtonsPage(page)
    buttons.open()
    buttons.right_click_button().click(button="right")
    assert buttons.get_right_click_button_message() == "You have done a right click"

def test_dynamic_click(page):
    buttons = ButtonsPage(page)
    buttons.open()
    buttons.dynamic_click_button().click()
    assert buttons.get_dynamic_click_button_message() == "You have done a dynamic click"