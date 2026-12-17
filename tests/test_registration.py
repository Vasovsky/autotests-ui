from uuid import uuid4

import pytest

from pages.dashboard_page import DashboardPage
from pages.registration_page import RegistrationPage


@pytest.mark.registration
@pytest.mark.regression
def test_successful_registration(
    registration_page: RegistrationPage, dashboard_page: DashboardPage
) -> None:
    suffix = uuid4().hex[:8]
    registration_page.open_registration_page()
    registration_page.fill_registration_form(
        email=f"user_{suffix}@example.com",
        username=f"user_{suffix}",
        password="password",
    )
    registration_page.click_registration_button()

    dashboard_page.check_current_url(DashboardPage.URL)
    dashboard_page.check_visible_dashboard_title()
