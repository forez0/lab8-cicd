Feature: Shopping cart and sorting

  Background:
    Given I am logged in as "standard_user"

  Scenario: Add two products to the cart
    When I add "Sauce Labs Backpack" to the cart
    And I add "Sauce Labs Bike Light" to the cart
    Then the cart badge should show 2

  Scenario: Remove a product from the cart
    When I add "Sauce Labs Backpack" to the cart
    And I remove "Sauce Labs Backpack" from the cart
    Then the cart badge should show 0

  Scenario: Sort products by price from low to high
    When I sort products by "lohi"
    Then product prices should be in ascending order
