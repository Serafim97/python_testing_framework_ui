from pages.home_page import HomePage

def test_open_demoqa(page):
   home = HomePage(page)
   home.goto()
   assert "demoqa" in home.get_title().lower()