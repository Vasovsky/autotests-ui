from pathlib import Path

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class CreateCoursePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.create_course_title = page.get_by_test_id(
            "create-course-toolbar-title-text"
        )
        self.create_course_button = page.get_by_test_id(
            "create-course-toolbar-create-course-button"
        )

        self.preview_empty_icon = page.get_by_test_id(
            "create-course-preview-empty-view-icon"
        )
        self.preview_empty_title = page.get_by_test_id(
            "create-course-preview-empty-view-title-text"
        )
        self.preview_empty_description = page.get_by_test_id(
            "create-course-preview-empty-view-description-text"
        )
        self.preview_image = page.get_by_test_id(
            "create-course-preview-image-upload-widget-preview-image"
        )
        self.preview_image_input = page.get_by_test_id(
            "create-course-preview-image-upload-widget-input"
        )
        self.upload_image_button = page.get_by_test_id(
            "create-course-preview-image-upload-widget-upload-button"
        )
        self.remove_image_button = page.get_by_test_id(
            "create-course-preview-image-upload-widget-remove-button"
        )
        self.image_upload_info_icon = page.get_by_test_id(
            "create-course-preview-image-upload-widget-info-icon"
        )
        self.image_upload_info_title = page.get_by_test_id(
            "create-course-preview-image-upload-widget-info-title-text"
        )
        self.image_upload_info_description = page.get_by_test_id(
            "create-course-preview-image-upload-widget-info-description-text"
        )

        self.title_input = page.get_by_test_id(
            "create-course-form-title-input"
        ).locator("input")
        self.estimated_time_input = page.get_by_test_id(
            "create-course-form-estimated-time-input"
        ).locator("input")
        self.description_input = page.get_by_test_id(
            "create-course-form-description-input"
        ).get_by_role("textbox")
        self.max_score_input = page.get_by_test_id(
            "create-course-form-max-score-input"
        ).locator("input")
        self.min_score_input = page.get_by_test_id(
            "create-course-form-min-score-input"
        ).locator("input")

        self.exercises_title = page.get_by_test_id(
            "create-course-exercises-box-toolbar-title-text"
        )
        self.create_exercise_button = page.get_by_test_id(
            "create-course-exercises-box-toolbar-create-exercise-button"
        )
        self.exercises_empty_icon = page.get_by_test_id(
            "create-course-exercises-empty-view-icon"
        )
        self.exercises_empty_title = page.get_by_test_id(
            "create-course-exercises-empty-view-title-text"
        )
        self.exercises_empty_description = page.get_by_test_id(
            "create-course-exercises-empty-view-description-text"
        )

    def check_visible_create_course_title(self) -> None:
        expect(self.create_course_title).to_be_visible()
        expect(self.create_course_title).to_have_text("Create course")

    def check_disabled_create_course_button(self) -> None:
        expect(self.create_course_button).to_be_visible()
        expect(self.create_course_button).to_be_disabled()

    def check_visible_image_preview_empty_view(self) -> None:
        expect(self.preview_empty_icon).to_be_visible()
        expect(self.preview_empty_title).to_be_visible()
        expect(self.preview_empty_title).to_have_text("No image selected")
        expect(self.preview_empty_description).to_be_visible()
        expect(self.preview_empty_description).to_have_text(
            "Preview of selected image will be displayed here"
        )

    def check_visible_image_upload_view(
        self, is_image_uploaded: bool
    ) -> None:
        expect(self.image_upload_info_icon).to_be_visible()
        expect(self.image_upload_info_title).to_be_visible()
        expect(self.image_upload_info_title).to_have_text(
            'Tap on "Upload image" button to select file'
        )
        expect(self.image_upload_info_description).to_be_visible()
        expect(self.image_upload_info_description).to_have_text(
            "Recommended file size 540X300"
        )
        expect(self.upload_image_button).to_be_visible()
        expect(self.upload_image_button).to_have_text("Upload image")

        if is_image_uploaded:
            expect(self.preview_image).to_be_visible()
            expect(self.preview_empty_title).not_to_be_visible()
            expect(self.remove_image_button).to_be_visible()
            expect(self.remove_image_button).to_have_text("Remove image")
        else:
            expect(self.preview_image).not_to_be_visible()
            expect(self.remove_image_button).not_to_be_visible()

    def check_visible_create_course_form(
        self,
        title: str,
        description: str,
        estimated_time: str,
        max_score: str,
        min_score: str,
    ) -> None:
        expect(self.title_input).to_be_visible()
        expect(self.title_input).to_have_value(title)
        expect(self.description_input).to_be_visible()
        expect(self.description_input).to_have_value(description)
        expect(self.estimated_time_input).to_be_visible()
        expect(self.estimated_time_input).to_have_value(estimated_time)
        expect(self.max_score_input).to_be_visible()
        expect(self.max_score_input).to_have_value(max_score)
        expect(self.min_score_input).to_be_visible()
        expect(self.min_score_input).to_have_value(min_score)

    def check_visible_exercises_title(self) -> None:
        expect(self.exercises_title).to_be_visible()
        expect(self.exercises_title).to_have_text("Exercises")

    def check_visible_create_exercise_button(self) -> None:
        expect(self.create_exercise_button).to_be_visible()
        expect(self.create_exercise_button).to_be_enabled()

    def check_visible_exercises_empty_view(self) -> None:
        expect(self.exercises_empty_icon).to_be_visible()
        expect(self.exercises_empty_title).to_be_visible()
        expect(self.exercises_empty_title).to_have_text(
            "There is no exercises"
        )
        expect(self.exercises_empty_description).to_be_visible()
        expect(self.exercises_empty_description).to_have_text(
            'Click on "Create exercise" button to create new exercise'
        )

    def upload_preview_image(self, path: str | Path) -> None:
        image_path = Path(__file__).resolve().parents[1] / path
        self.preview_image_input.set_input_files(image_path)

    def fill_create_course_form(
        self,
        title: str,
        description: str,
        estimated_time: str,
        max_score: str,
        min_score: str,
    ) -> None:
        self.title_input.fill(title)
        self.description_input.fill(description)
        self.estimated_time_input.fill(estimated_time)
        self.max_score_input.fill(max_score)
        self.min_score_input.fill(min_score)

    def click_create_course_button(self) -> None:
        expect(self.create_course_button).to_be_enabled()
        self.create_course_button.click()
