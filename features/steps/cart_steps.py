"""Step definitions for cart.feature."""
from behave import when, then


@when('I add "{product}" to the cart')
def add_product(context, product):
    context.inventory_page.add_to_cart(product)


@when('I remove "{product}" from the cart')
def remove_product(context, product):
    context.inventory_page.remove_from_cart(product)


@then("the cart badge should show {count:d}")
def cart_badge_shows(context, count):
    actual = context.inventory_page.cart_count()
    assert actual == count, f"Expected {count} items in cart, got {actual}"


@when('I sort products by "{value}"')
def sort_products(context, value):
    context.inventory_page.sort_by(value)


@then("product prices should be in ascending order")
def prices_ascending(context):
    prices = context.inventory_page.prices()
    assert prices == sorted(prices), f"Prices are not sorted: {prices}"
