from playwright.sync_api import Page

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    URL = (
        "https://nikita-filonov.github.io/"
        "qa-automation-engineer-ui-course/#/auth/registration"
    )

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.email_input = page.get_by_test_id(
            "registration-form-email-input"
        ).locator("input")
        self.username_input = page.get_by_test_id(
            "registration-form-username-input"
        ).locator("input")
        self.password_input = page.get_by_test_id(
            "registration-form-password-input"
        ).locator("input")
        self.registration_button = page.get_by_test_id(
            "registration-page-registration-button"
        )

    def open_registration_page(self) -> None:
        self.visit(self.URL)

    def fill_registration_form(
        self, email: str, username: str, password: str
    ) -> None:
        self.email_input.fill(email)
        self.username_input.fill(username)
        self.password_input.fill(password)

    def click_registration_button(self) -> None:
        self.registration_button.click()
