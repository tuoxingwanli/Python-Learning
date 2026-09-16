def validate_config(
    config: dict[str, object],
) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    allowed_keys = {"app_name", "database", "features"}
    required_keys = allowed_keys

    missing = required_keys - config.keys()
    unknown = config.keys() - allowed_keys

    if missing:
        errors.append(f"缺少字段: {sorted(missing)}")
    if unknown:
        warnings.append(f"未知字段: {sorted(unknown)}")

    app_name = config.get("app_name")
    if not isinstance(app_name, str) or not app_name.strip():
        errors.append("app_name必须是非空字符串")

    database = config.get("database")
    if not isinstance(database, dict):
        errors.append("database必须是字典")
    else:
        host = database.get("host")
        if not isinstance(host, str) or not host.strip():
            errors.append("database.host必须是非空字符串")

        port = database.get("port")
        valid_port = (
            isinstance(port, int)
            and not isinstance(port, bool)
            and 1 <= port <= 65535
        )
        if not valid_port:
            errors.append("database.port必须是1到65535的整数")

    features = config.get("features")
    if not isinstance(features, list):
        errors.append("features必须是列表")
    else:
        valid_features = all(
            isinstance(item, str) and bool(item.strip())
            for item in features
        )
        if not valid_features:
            errors.append("features只能包含非空字符串")
        elif len(features) != len(set(features)):
            errors.append("features不能包含重复项")

    return errors, warnings

valid = {
    "app_name": "knowledge-app",
    "database": {"host": "127.0.0.1", "port": 5432},
    "features": ["search", "export"],
}
assert validate_config(valid) == ([], [])

invalid = {
    "app_name": "  ",
    "database": {"host": "", "port": True},
    "features": ["search", "search"],
    "debug": True,
}
errors, warnings = validate_config(invalid)
assert len(errors) == 4
assert warnings == ["未知字段: ['debug']"]

