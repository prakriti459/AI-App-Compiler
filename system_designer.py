def design_system(intent):

    entities = ["users"]

    if "contacts" in intent["features"]:
        entities.append("contacts")

    if "payments" in intent["features"]:
        entities.append("payments")

    pages = ["dashboard"]

    if "login" in intent["features"]:
        pages.append("login")

    return {
        "entities": entities,
        "pages": pages,
        "api_groups": [
            "auth",
            "core"
        ]
    }