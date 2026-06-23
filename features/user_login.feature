Feature: User Login
  As a registered user
  I want to log into the system
  So that I can access my account

  Background:
    Given the user database is initialized

  Scenario: Successful login with valid credentials
    Given a user exists with email "ashok@example.com" and password "secure123"
    When they attempt to login with email "ashok@example.com" and password "secure123"
    Then the login should succeed
    And they should receive an access token

  Scenario: Failed login with wrong password
    Given a user exists with email "ashok@example.com" and password "secure123"
    When they attempt to login with email "ashok@example.com" and password "wrongpass"
    Then the login should fail
    And the error message should be "Invalid credentials"

  Scenario: Failed login with unregistered email
    When they attempt to login with email "unknown@example.com" and password "anypass"
    Then the login should fail
    And the error message should be "User not found"

  Scenario: Login token expires after logout
    Given a user exists with email "ashok@example.com" and password "secure123"
    When they attempt to login with email "ashok@example.com" and password "secure123"
    And they logout
    Then their token should be invalidated
