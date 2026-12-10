import pytest

from pages.dashboard_page import DashboardPage


@pytest.mark.dashboard
@pytest.mark.regression
def test_dashboard_displaying(
    dashboard_page_with_state: DashboardPage,
) -> None:
    dashboard_page_with_state.sidebar.check_visible()
    dashboard_page_with_state.navbar.check_visible("username")
    dashboard_page_with_state.check_visible_dashboard_title()
