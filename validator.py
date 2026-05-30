def validate(schema):

    errors = []

    tables = schema["database"]["tables"]

    endpoints = schema["api"]["endpoints"]

    if "users" not in tables:
        errors.append("Users table missing")

    if "/login" not in endpoints:
        errors.append("Login endpoint missing")

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }