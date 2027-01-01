import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://www.practiceqaautomation.com/playwright?utm_source=chatgpt.com"


# 1)page.get_by_alt_text()
# 2)page.get_by_text()
# 3)page.get_by_role()  --button
# 4)page.get_by_label()
# 5)page.get_by_placeholder()
# 6)page.get_by_title()
# 7)page.get_by_test_id()

def test_verify_pwlocators(page:Page,base_url):
    page.goto(base_url)
    page.wait_for_timeout(3000)
    expect(page).to_have_url("https://www.practiceqaautomation.com/playwright?utm_source=chatgpt.com")


    # 1)page.get_by_alt_text()

    logo=page.get_by_alt_text("PracticeQAAutomation logo")
    print('hardcode logo:',logo)
    #expect(page.get_by_alt_text("PracticeQAAutomation logo")).to_be_visible()
    expect(logo).to_be_visible()


    # 2)page.get_by_text()
    expect(page.get_by_text("Pick an app to automate")).to_be_visible()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("1. Set up")).to_be_visible()
    page.wait_for_timeout(1000)
    expect(page.get_by_text("2. Your first test")).to_be_visible()
    page.wait_for_timeout(1000)


    # 3)page.get_by_role()
    expect(page.get_by_role("heading",name="Practicing another tool?")).to_be_visible()
    page.wait_for_timeout(1000)

    # 4)page.get_by_label
    page.goto("https://shop.qaautomationlabs.com/?utm_source=chatgpt.com")
    page.wait_for_timeout(10000)
    page.goto("https://shop.qaautomationlabs.com/register.php")
    page.wait_for_timeout(1000)
    page.get_by_label("First Name").fill("Devika Nair")
    page.wait_for_timeout(5000)
    page.get_by_label("Last Name").fill("Nair")
    page.wait_for_timeout(5000)
    page.get_by_label("E-Mail").fill("devikanairkl@gmail.com")



    # 5) page.get_by_placeholder()
    page.get_by_placeholder("Telephone").fill("9014305110")
    page.get_by_placeholder("Password",exact=True).fill("Nayana@Devika1")
    page.get_by_placeholder("Password Confirm").fill("Nayana@Devika1")
    page.wait_for_timeout(10000)

    # 6)page.get_by_title
    page.goto("https://testautomationpractice.blogspot.com/")
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    expect(page.get_by_title("Home page link")).to_have_text("Home")
    expect(page.get_by_title("HyperText Markup Language")).to_have_text("HTML")
    # 7)page.get_by_test_id()
    expect(page.get_by_test_id("profile-name")).to_have_text("John Doe")
    expect(page.get_by_test_id("profile-email")).to_have_text("john.doe@example.com")





    #assertion here checking url correct or not here(Validations)
    #expect(page).to_have_url("https://www.instagram.com/") # expected url