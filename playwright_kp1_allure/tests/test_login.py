
import allure
from playwright.sync_api import expect


@allure.title("Verify successful login")
def test_login(page):

    with allure.step("Enter username"):
        page.locator("#user-name").fill("standard_user")

    with allure.step("Enter password"):
        page.locator("#password").fill("secret_sauce")

    with allure.step("Click login button"):
        page.locator("#login-button").click()

    with allure.step("Verify successful login"):
        expect(page).to_have_url(
            "https://www.saucedemo.com/inventory.html"
        )

    with allure.step("Take screenshot"):
        allure.attach(
            page.screenshot(),
            name="Login Screenshot",
            attachment_type=allure.attachment_type.PNG
        )
