from playwright.sync_api import Page, expect

from components.navbar_component import NavbarComponent
from components.sidebar_component import SidebarComponent
from pages.base_page import BasePage


class CoursesListPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.sidebar = SidebarComponent(page)
        self.navbar = NavbarComponent(page)

        self.courses_title = page.get_by_test_id(
            "courses-list-toolbar-title-text"
        )
        self.create_course_button = page.get_by_test_id(
            "courses-list-toolbar-create-course-button"
        )
        self.empty_view_icon = page.get_by_test_id(
            "courses-list-empty-view-icon"
        )
        self.empty_view_title = page.get_by_test_id(
            "courses-list-empty-view-title-text"
        )
        self.empty_view_description = page.get_by_test_id(
            "courses-list-empty-view-description-text"
        )
        self.course_titles = page.get_by_test_id("course-widget-title-text")
        self.course_images = page.get_by_test_id("course-preview-image")
        self.course_estimated_times = page.get_by_test_id(
            "course-estimated-time-info-row-view-text"
        )
        self.course_max_scores = page.get_by_test_id(
            "course-max-score-info-row-view-text"
        )
        self.course_min_scores = page.get_by_test_id(
            "course-min-score-info-row-view-text"
        )

    def check_visible_courses_title(self) -> None:
        expect(self.courses_title).to_be_visible()
        expect(self.courses_title).to_have_text("Courses")

    def check_visible_create_course_button(self) -> None:
        expect(self.create_course_button).to_be_visible()
        expect(self.create_course_button).to_be_enabled()

    def check_visible_empty_view(self) -> None:
        expect(self.empty_view_icon).to_be_visible()
        expect(self.empty_view_title).to_be_visible()
        expect(self.empty_view_title).to_have_text("There is no results")
        expect(self.empty_view_description).to_be_visible()
        expect(self.empty_view_description).to_have_text(
            "Results from the load test pipeline will be displayed here"
        )

    def check_visible_course_card(
        self,
        index: int,
        title: str,
        estimated_time: str,
        max_score: str,
        min_score: str,
    ) -> None:
        expect(self.course_titles.nth(index)).to_be_visible()
        expect(self.course_titles.nth(index)).to_have_text(title)
        expect(self.course_images.nth(index)).to_be_visible()
        expect(self.course_estimated_times.nth(index)).to_be_visible()
        expect(self.course_estimated_times.nth(index)).to_have_text(
            f"Estimated time: {estimated_time}"
        )
        expect(self.course_max_scores.nth(index)).to_be_visible()
        expect(self.course_max_scores.nth(index)).to_have_text(
            f"Max score: {max_score}"
        )
        expect(self.course_min_scores.nth(index)).to_be_visible()
        expect(self.course_min_scores.nth(index)).to_have_text(
            f"Min score: {min_score}"
        )
