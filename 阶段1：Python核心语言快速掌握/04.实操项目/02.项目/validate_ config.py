def validate_config(config: dict[str, object]) -> list[str]:
    errors: list[str] = []
    required_keys = {"app_name", "database", "features"}

    missing = required_keys - config.keys()
    if missing:
        errors.append(f"缺少字段：{sorted(missing)}")

    database = config.get("database")
    if not isinstance(database, dict):
        errors.append("database必须是字典")
    else:
        if "host" not in database:
            errors.append("database缺少host")
            port = database.get("port")
            if not isinstance(port, int) or isinstance(port, bool):
                errors.append("database.port必须是整数")

    features = config.get("features")
    if not isinstance(features, list):
        errors.append("features必须是列表")

    return errors


config = {
    "app_name": "my_app",
    "database": {
        "host": "127.0.0.1",
        "port": 8000,
    },
    "features": ["login", "search"],
}

result = validate_config(config)
print(result)

config2 = {
    "app_name": "my_app",
    "database": {
        "port": "8000",
    },
    "features": "login",
}

result = validate_config(config2)
print(result)