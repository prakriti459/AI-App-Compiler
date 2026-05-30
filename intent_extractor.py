def extract_intent(prompt):

    prompt_lower = prompt.lower()

    app_name = "Custom App"

    if "crm" in prompt_lower:
        app_name = "CRM"

    elif "hospital" in prompt_lower:
        app_name = "Hospital Management System"

    elif "library" in prompt_lower:
        app_name = "Library Management System"

    elif "school" in prompt_lower:
        app_name = "School Management System"

    features = []

    if "login" in prompt_lower:
        features.append("login")

    if "payment" in prompt_lower:
        features.append("payments")

    if "contact" in prompt_lower:
        features.append("contacts")

    if "dashboard" in prompt_lower:
        features.append("dashboard")

    return {
        "app_name": app_name,
        "features": features,
        "roles": ["admin", "user"]
    }