from .base_page import BasePage

class HomePage(BasePage):
    def open_alerts(self):
        self.goto("/alertsWindows")

    def open_elements(self):
        self.goto("/elements")
