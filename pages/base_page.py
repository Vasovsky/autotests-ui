from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def visit(self, url: str) -> None:
        self.page.goto(url)

    def check_current_url(self, url: str) -> None:
        expect(self.page).to_have_url(url)
