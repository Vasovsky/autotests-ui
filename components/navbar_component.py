from playwright.sync_api import Page, expect


class NavbarComponent:
    def __init__(self, page: Page) -> None:
        self.app_title = page.get_by_test_id(
            "navigation-navbar-app-title-text"
        )
        self.welcome_title = page.get_by_test_id(
            "navigation-navbar-welcome-title-text"
        )

    def check_visible(self, username: str) -> None:
        expect(self.app_title).to_be_visible()
        expect(self.app_title).to_have_text("UI Course")
        expect(self.welcome_title).to_be_visible()
        expect(self.welcome_title).to_have_text(f"Welcome, {username}!")
