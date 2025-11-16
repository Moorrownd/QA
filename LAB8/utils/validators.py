def validate_product_fields(actual: dict, expected: dict):
    """
    Сравниваем все поля из expected с ответом actual,
    кроме 'id' и 'alias', т.к. сервер генерирует их сам.
    """
    errors = []
    for key, expected_value in expected.items():
        if key in ("id", "alias"):
            continue
        actual_value = actual.get(key)
        if str(actual_value) != str(expected_value):
            errors.append(f"Поле '{key}' отличается: ожидается '{expected_value}', получено '{actual_value}'")
    assert not errors, "\n".join(errors)