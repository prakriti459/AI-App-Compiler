def generate_schema(design):

    tables = design["entities"]

    endpoints = []

    for table in tables:
        endpoints.append(f"/{table}")

    return {
        "database": {
            "tables": tables
        },
        "api": {
            "endpoints": endpoints
        },
        "ui": {
            "pages": design["pages"]
        },
        "auth": {
            "roles": [
                "admin",
                "user"
            ]
        }
    }