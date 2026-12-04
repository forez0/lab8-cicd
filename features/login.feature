Feature: Login to SauceDemo
  As a shop user
  I want to log in
  So that I can see the products

  Background:
    Given I open the login page

  Scenario: Successful login with valid credentials
    When I log in as "standard_user" with password "secret_sauce"
    Then I should see the "Products" page
    And I should see 6 products

  Scenario: Locked out user cannot log in
    When I log in as "locked_out_user" with password "secret_sauce"
    Then I should see the error "Sorry, this user has been locked out."

  Scenario Outline: Login with invalid data shows an error
    When I log in as "<username>" with password "<password>"
    Then I should see the error "<error>"

    Examples:
      | username      | password     | error                                                                     |
      | standard_user | wrong_pass   | Username and password do not match any user in this service               |
      | wrong_user    | secret_sauce | Username and password do not match any user in this service               |
