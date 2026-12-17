import re
from collections.abc import Iterator
from uuid import uuid4

import pytest
from playwright.sync_api import Page, Playwright, expect

from pages.dashboard_page import DashboardPage
from pages.registration_page import RegistrationPage


@pytest.fixture
def chromium_page(playwright: Playwright) -> Iterator[Page]:
    browser = playwright.chromium.launch(headless=False)
    try:
        yield browser.new_page()
    finally:
        browser.close()


@pytest.fixture(scope="session")
def initialize_browser_state(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)

    try:
        context = browser.new_context()

        try:
            page = context.new_page()

            suffix = uuid4().hex[:8]
            email = f"student_{suffix}@example.com"
            username = "username"
            password = "qwerty123"

            registration_page = RegistrationPage(page)
            registration_page.open_registration_page()
            registration_page.fill_registration_form(email, username, password)
            registration_page.click_registration_button()
            expect(page).to_have_url(re.compile(r".*/#/dashboard"))

            context.storage_state(path="browser-state.json")
        finally:
            context.close()
    finally:
        browser.close()


@pytest.fixture(scope="function")
def chromium_page_with_state(
    initialize_browser_state,
    playwright: Playwright,
) -> Iterator[Page]:
    browser = playwright.chromium.launch(headless=False)

    try:
        context = browser.new_context(
            storage_state="browser-state.json"
        )

        try:
            page = context.new_page()
            yield page
        finally:
            context.close()
    finally:
        browser.close()


@pytest.fixture
def dashboard_page_with_state(
    chromium_page_with_state: Page,
) -> DashboardPage:
    dashboard_page = DashboardPage(chromium_page_with_state)
    dashboard_page.visit(DashboardPage.URL)
    return dashboard_page
