import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://www.instagram.com/"

def test_verifyPageUrl(page:Page,base_url):
    page.goto(base_url)
    page.wait_for_timeout(3000)
    #assertion here checking url correct or not here(Validations)
    expect(page).to_have_url("https://www.instagram.com/") # expected url

    # 2) title validations

def test_verifyTitle(page:Page,base_url):
    page.goto(base_url)
    expect(page).to_have_title("Instagram")
    page.wait_for_timeout(3000)





#few points about playwright
    # 1 launch browser
    # page.goto()-->used to launch browser,pass url of application and
    #pw provides own assertions
    # default browser is chrome
    #which brs do u want execute ,execute parallel or serial ,headless mode or headed mode through cmd line
    # 2 modes of execution headless mode and headed mode,default mode is headless mode without ui,it executes backend
    # headed mode with UI ,executes with UI
    # headless -Without UI
    #headed -with UI ,we can see all interactions with all elements