def validate_not_empty(value, field_name):
    if not value or not value.strip():
        raise ValueError(f"{field_name} cannot be empty")

def validate_string(value, field_name):
    if not isinstance(value, str):
        raise ValueError(f"{field_name} must be a string")

def safe_file_path(path):
    import os
    abs_path = os.path.abspath(path)
    data_dir = os.path.abspath("data")
    if not abs_path.startswith(data_dir):
        raise ValueError("Unsafe file path")
    return abs_path