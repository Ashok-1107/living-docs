def before_scenario(context, scenario):
    """Reset auth system before each scenario."""
    from features.steps.auth_app import AuthSystem
    context.auth = AuthSystem()
    context.result = None
    context.error = None
    context.token = None
