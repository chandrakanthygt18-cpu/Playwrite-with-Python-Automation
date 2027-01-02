import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://demowebshop.tricentis.com/"

#tag id
#tag class
#tag attributes
# tag class attributes

def test_verify_orangeHRM(page:Page,base_url):
    page.goto(base_url)
    page.wait_for_timeout(3000)

    #tag and id combinations

    # page.locator("input#small-searchterms").fill("Laptops")
    # page.wait_for_timeout(3000)

    #tag &

    # page.locator("input.search-box-text").fill("T Shirts")


    # tag and attribute
    #page.locator("input[name='q']").fill("Nayana")

    #tag class and attribute
    page.locator("input.search-box-text[name='q']").click()




