from .base_page import BasePage

class ButtonsPage(BasePage):
    def open(self):
        """navigate to buttons page"""
        self.goto("/buttons")

    def double_click_button(self):
        """return the double click button"""
        return self.page.locator("#doubleClickBtn")

    def right_click_button(self):
        """return the right-click button"""
        return self.page.locator("#rightClickBtn")

    def dynamic_click_button(self):
        """return the dynamic click button"""
        return self.page.get_by_role("button",name="Click Me",exact=True)

    def get_double_click_button_message(self):
        """return the double click button"""
        return self.page.locator("#doubleClickMessage").inner_text()

    def get_right_click_button_message(self):
        """return the right click button"""
        return self.page.locator("#rightClickMessage").inner_text()

    def get_dynamic_click_button_message(self):
        """return the dynamic click button"""
        return self.page.locator("#dynamicClickMessage").inner_text()