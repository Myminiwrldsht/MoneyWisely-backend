def clean_text(value, field_name):
    if isinstance(value, str) and value.strip():
        return value.strip()
    else:
        raise ValueError(f"The {field_name} must not be empty")