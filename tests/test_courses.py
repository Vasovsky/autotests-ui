import pytest
from playwright.sync_api import Page, expect

from pages.courses_list_page import CoursesListPage
from pages.create_course_page import CreateCoursePage


COURSES_URL = (
    "https://nikita-filonov.github.io/"
    "qa-automation-engineer-ui-course/#/courses"
)

CREATE_COURSE_URL = f"{COURSES_URL}/create"


@pytest.mark.courses
@pytest.mark.regression
def test_empty_courses_list(chromium_page_with_state: Page) -> None:
    courses_list_page = CoursesListPage(chromium_page_with_state)

    courses_list_page.visit(COURSES_URL)
    courses_list_page.check_current_url(COURSES_URL)
    courses_list_page.navbar.check_visible("username")
    courses_list_page.sidebar.check_visible()
    courses_list_page.check_visible_courses_title()
    courses_list_page.check_visible_create_course_button()
    courses_list_page.check_visible_empty_view()


@pytest.mark.courses
@pytest.mark.regression
def test_create_course(chromium_page_with_state: Page) -> None:
    create_course_page = CreateCoursePage(chromium_page_with_state)
    courses_list_page = CoursesListPage(chromium_page_with_state)

    create_course_page.visit(CREATE_COURSE_URL)
    create_course_page.check_visible_create_course_title()
    create_course_page.check_disabled_create_course_button()
    create_course_page.check_visible_image_preview_empty_view()
    create_course_page.check_visible_image_upload_view(
        is_image_uploaded=False
    )
    create_course_page.check_visible_create_course_form(
        title="",
        description="",
        estimated_time="",
        max_score="0",
        min_score="0",
    )
    create_course_page.check_visible_exercises_title()
    create_course_page.check_visible_create_exercise_button()
    create_course_page.check_visible_exercises_empty_view()

    create_course_page.upload_preview_image("./testdata/files/image.png")
    create_course_page.check_visible_image_upload_view(
        is_image_uploaded=True
    )
    create_course_page.fill_create_course_form(
        title="Playwright",
        estimated_time="2 weeks",
        description="Playwright",
        max_score="100",
        min_score="10",
    )
    create_course_page.click_create_course_button()

    expect(chromium_page_with_state).to_have_url(COURSES_URL)
    courses_list_page.check_visible_courses_title()
    courses_list_page.check_visible_create_course_button()
    courses_list_page.check_visible_course_card(
        index=0,
        title="Playwright",
        estimated_time="2 weeks",
        max_score="100",
        min_score="10",
    )
