from playwright.sync_api import Page, expect

from components.navbar_component import NavbarComponent
from components.sidebar_component import SidebarComponent
from pages.base_page import BasePage


class DashboardPage(BasePage):
    URL = (
        "https://nikita-filonov.github.io/"
        "qa-automation-engineer-ui-course/#/dashboard"
    )

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.sidebar = SidebarComponent(page)
        self.navbar = NavbarComponent(page)

        self.dashboard_title = page.get_by_test_id(
            "dashboard-toolbar-title-text"
        )

    def check_visible_dashboard_title(self) -> None:
        expect(self.dashboard_title).to_be_visible()
        expect(self.dashboard_title).to_have_text("Dashboard")
