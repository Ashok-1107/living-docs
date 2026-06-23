Feature: Password Management
  As a registered user
  I want to manage my password
  So that I can keep my account secure

  Background:
    Given the user database is initialized
    And a user exists with email "ashok@example.com" and password "secure123"

  Scenario: Successfully change password
    Given they are logged in as "ashok@example.com" with password "secure123"
    When they change their password to "newsecure456"
    Then the password change should succeed
    And they should be able to login with the new password "newsecure456"

  Scenario: Change password fails with wrong current password
    Given they are logged in as "ashok@example.com" with password "secure123"
    When they try to change password with wrong current password "wrongpass" to "newpass123"
    Then the password change should fail
    And the error message should be "Current password incorrect"

  Scenario: New password cannot be same as old password
    Given they are logged in as "ashok@example.com" with password "secure123"
    When they try to change password with wrong current password "secure123" to "secure123"
    Then the password change should fail
    And the error message should be "New password must differ from current"
