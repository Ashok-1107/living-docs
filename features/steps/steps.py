from behave import given, when, then
from features.steps.auth_app import AuthSystem, AuthError


# ── Background ────────────────────────────────────────────────────────────────

@given("the user database is initialized")
def step_init_db(context):
    context.auth = AuthSystem()
    context.result = None
    context.error = None
    context.token = None


# ── Given steps ───────────────────────────────────────────────────────────────

@given('a user exists with email "{email}" and password "{password}"')
def step_user_exists(context, email, password):
    context.auth.register(email, password)


@given('they are logged in as "{email}" with password "{password}"')
def step_logged_in(context, email, password):
    result = context.auth.login(email, password)
    context.token = result["token"]
    context.logged_in_email = email
    context.logged_in_password = password


# ── When steps ────────────────────────────────────────────────────────────────

@when('they attempt to login with email "{email}" and password "{password}"')
def step_attempt_login(context, email, password):
    try:
        context.result = context.auth.login(email, password)
        context.token = context.result.get("token")
        context.error = None
    except AuthError as e:
        context.result = None
        context.error = str(e)


@when('a new user registers with email "{email}" and password "{password}"')
def step_register(context, email, password):
    try:
        context.result = context.auth.register(email, password)
        context.error = None
    except AuthError as e:
        context.result = None
        context.error = str(e)


@when("they logout")
def step_logout(context):
    context.auth.logout(context.token)
    context.logged_out_token = context.token


@when('they change their password to "{new_password}"')
def step_change_password(context, new_password):
    try:
        context.result = context.auth.change_password(
            context.logged_in_email,
            context.logged_in_password,
            new_password
        )
        context.error = None
        context.logged_in_password = new_password
    except AuthError as e:
        context.result = None
        context.error = str(e)


@when('they try to change password with wrong current password "{current}" to "{new}"')
def step_change_password_wrong(context, current, new):
    try:
        context.result = context.auth.change_password(
            context.logged_in_email, current, new
        )
        context.error = None
    except AuthError as e:
        context.result = None
        context.error = str(e)


# ── Then steps ────────────────────────────────────────────────────────────────

@then("the login should succeed")
def step_login_success(context):
    assert context.result is not None, "Expected login to succeed but it failed"
    assert context.result.get("success") is True


@then("the login should fail")
def step_login_fail(context):
    assert context.result is None, "Expected login to fail but it succeeded"
    assert context.error is not None


@then("they should receive an access token")
def step_has_token(context):
    assert context.token is not None, "Expected a token but got None"
    assert len(context.token) > 0


@then('the error message should be "{expected_message}"')
def step_error_message(context, expected_message):
    assert context.error == expected_message, \
        f"Expected error '{expected_message}' but got '{context.error}'"


@then("the registration should succeed")
def step_registration_success(context):
    assert context.result is not None, "Expected registration to succeed"
    assert context.result.get("success") is True


@then("the registration should fail")
def step_registration_fail(context):
    assert context.result is None, "Expected registration to fail but it succeeded"


@then("the user should be stored in the system")
def step_user_stored(context):
    email = context.result.get("email") if context.result else None
    assert email in context.auth.users, f"User {email} not found in system"


@then("their token should be invalidated")
def step_token_invalidated(context):
    assert not context.auth.is_token_valid(context.logged_out_token), \
        "Expected token to be invalid after logout"


@then("the password change should succeed")
def step_password_change_success(context):
    assert context.error is None, f"Expected success but got error: {context.error}"


@then("the password change should fail")
def step_password_change_fail(context):
    assert context.error is not None, "Expected password change to fail"


@then('they should be able to login with the new password "{new_password}"')
def step_login_new_password(context, new_password):
    result = context.auth.login(context.logged_in_email, new_password)
    assert result.get("success") is True
