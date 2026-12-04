"""Step definitions for login.feature."""
from behave import given, when, then

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@given("I open the login page")
def open_login_page(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.open_page()


@given('I am logged in as "{username}"')
def logged_in_as(context, username):
    context.login_page = LoginPage(context.driver)
    context.login_page.open_page()
    context.login_page.login(username, "secret_sauce")
    context.inventory_page = InventoryPage(context.driver)
    assert context.inventory_page.title() == "Products"


@when('I log in as "{username}" with password "{password}"')
def log_in(context, username, password):
    context.login_page.login(username, password)


@then('I should see the "{title}" page')
def should_see_page(context, title):
    context.inventory_page = InventoryPage(context.driver)
    actual = context.inventory_page.title()
    assert actual == title, f"Expected page '{title}', got '{actual}'"


@then("I should see {count:d} products")
def should_see_products(context, count):
    actual = context.inventory_page.items_count()
    assert actual == count, f"Expected {count} products, got {actual}"


@then('I should see the error "{message}"')
def should_see_error(context, message):
    actual = context.login_page.error_text()
    assert message in actual, f"Expected error containing '{message}', got '{actual}'"
