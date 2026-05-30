def repair(schema, validation):

    if validation["valid"]:
        return schema

    if "users" not in schema["database"]["tables"]:
        schema["database"]["tables"].append("users")

    if "/login" not in schema["api"]["endpoints"]:
        schema["api"]["endpoints"].append("/login")

    return schema