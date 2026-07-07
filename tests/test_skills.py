"""Skills tab tests (list, filter, sort, create menu, skill detail)."""
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.skill_detail_page import SkillDetailPage
from pages.skills_page import SkillsPage

SKILL = "invoice-extraction"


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
