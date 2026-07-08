"""Skills tab tests (list, filter, sort, create menu, skill detail, upload)."""
import zipfile

from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.skill_detail_page import SkillDetailPage
from pages.skills_page import SkillsPage, UploadSkillDialog

SKILL = "invoice-extraction"
UPLOAD_SKILL_NAME = "qa-upload-test-skill"


def _open_skills(home: HomePage) -> SkillsPage:
    home.open("Skills")
    skills = SkillsPage(home.page)
    skills.expect_loaded()
    return skills


def test_skills_loads(home: HomePage):
    _open_skills(home)


def test_skills_filter(home: HomePage):
    skills = _open_skills(home)
    skills.filter_skills(SKILL)
    expect(skills.skill_row(SKILL).first).to_be_visible()


def test_skills_create_menu(home: HomePage):
    skills = _open_skills(home)
    skills.open_create_menu()
    expect(skills.build_with_orion_item).to_be_visible()
    expect(skills.upload_skill_item).to_be_visible()


def test_skills_sort_by_name(home: HomePage):
    skills = _open_skills(home)
    skills.sort_by("Name")
    skills.expect_loaded()  # table still renders after sorting


def test_open_skill_detail(home: HomePage):
    skills = _open_skills(home)
    skills.open_skill(SKILL)
    detail = SkillDetailPage(home.page)
    detail.expect_loaded(SKILL)
    # File tabs are switchable.
    detail.open_file("schema.json")
    expect(detail.file_button("schema.json")).to_be_visible()


def test_upload_skill_e2e(home: HomePage, tmp_path):
    """Create a skill by uploading a .zip (SKILL.md). Creates a real skill."""
    skill_md = (
        "---\n"
        f"name: {UPLOAD_SKILL_NAME}\n"
        "description: Temporary skill uploaded by the automated E2E test suite.\n"
        "---\n\n"
        "# QA Upload Test Skill\n\n"
        "Created by an automated Playwright test to verify the upload flow.\n"
    )
    zip_path = tmp_path / f"{UPLOAD_SKILL_NAME}.zip"
    with zipfile.ZipFile(zip_path, "w") as z:
        z.writestr("SKILL.md", skill_md)

    skills = _open_skills(home)
    dialog = skills.open_upload_skill()
    dialog.expect_open()
    dialog.upload(zip_path)
    # The uploaded skill appears in the table (filter to find it).
    skills.filter_skills(UPLOAD_SKILL_NAME)
    expect(skills.skill_row(UPLOAD_SKILL_NAME).first).to_be_visible(timeout=60000)
