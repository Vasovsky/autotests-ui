from playwright.sync_api import Page, expect


class SidebarComponent:
    def __init__(self, page: Page) -> None:
        self.dashboard_button = page.get_by_test_id(
            "dashboard-drawer-list-item-button"
        )
        self.dashboard_icon = page.get_by_test_id(
            "dashboard-drawer-list-item-icon"
        )
        self.dashboard_title = page.get_by_test_id(
            "dashboard-drawer-list-item-title-text"
        )
        self.courses_button = page.get_by_test_id(
            "courses-drawer-list-item-button"
        )
        self.courses_icon = page.get_by_test_id(
            "courses-drawer-list-item-icon"
        )
        self.courses_title = page.get_by_test_id(
            "courses-drawer-list-item-title-text"
        )
        self.logout_button = page.get_by_test_id(
            "logout-drawer-list-item-button"
        )
        self.logout_icon = page.get_by_test_id(
            "logout-drawer-list-item-icon"
        )
        self.logout_title = page.get_by_test_id(
            "logout-drawer-list-item-title-text"
        )

    def check_visible(self) -> None:
        expect(self.dashboard_button).to_be_visible()
        expect(self.dashboard_icon).to_be_visible()
        expect(self.dashboard_title).to_be_visible()
        expect(self.dashboard_title).to_have_text("Dashboard")

        expect(self.courses_button).to_be_visible()
        expect(self.courses_icon).to_be_visible()
        expect(self.courses_title).to_be_visible()
        expect(self.courses_title).to_have_text("Courses")

        expect(self.logout_button).to_be_visible()
        expect(self.logout_icon).to_be_visible()
        expect(self.logout_title).to_be_visible()
        expect(self.logout_title).to_have_text("Logout")
