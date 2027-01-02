import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"


# 1)page.get_by_alt_text()
# 2)page.get_by_text()
# 3)page.get_by_role()  --button
# 4)page.get_by_label()
# 5)page.get_by_placeholder()
# 6)page.get_by_title()
# 7)page.get_by_test_id()

def test_verify_orangeHRM(page:Page,base_url):
    page.goto(base_url)
    page.wait_for_timeout(3000)
    page.get_by_placeholder("Username").fill("Admin")
    page.get_by_placeholder("Password").fill("admin123")
    page.locator("[type='submit']").click()
    page.wait_for_timeout(3000)

    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")
    expect(page.get_by_role("heading",name="Dashboard")).to_be_visible()
    page.wait_for_timeout(3000)
