class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, path=""):
        from config.config import BASE_URL
        full_url = BASE_URL + path
        # only navigate if not already at the url
        if getattr(self.page, "_last_url", None) != full_url:
            self.page.goto(full_url)
            self.page._last_url = full_url

    def get_title(self):
        return self.page.title()
