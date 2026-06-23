Feature: User Registration
  As a new visitor
  I want to create an account
  So that I can access the system

  Background:
    Given the user database is initialized

  Scenario: Successful registration with valid details
    When a new user registers with email "newuser@example.com" and password "mypassword"
    Then the registration should succeed
    And the user should be stored in the system

  Scenario: Registration fails with duplicate email
    Given a user exists with email "ashok@example.com" and password "secure123"
    When a new user registers with email "ashok@example.com" and password "newpass"
    Then the registration should fail
    And the error message should be "Email already registered"

  Scenario: Registration fails with short password
    When a new user registers with email "test@example.com" and password "abc"
    Then the registration should fail
    And the error message should be "Password too short"

  Scenario: Registration fails with invalid email format
    When a new user registers with email "not-an-email" and password "validpass"
    Then the registration should fail
    And the error message should be "Invalid email format"
