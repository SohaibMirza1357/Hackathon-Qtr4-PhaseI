"""Validators - Input validation helper functions."""

# Result type: (success_value, error_message)
# On success: (value, None)
# On error: (None, "error message")


def validate_description(description: str) -> tuple[str | None, str | None]:
    """Validate a todo description.

    Args:
        description: The description to validate.

    Returns:
        Tuple of (trimmed_description, None) on success,
        or (None, error_message) on failure.
    """
    if not description or not description.strip():
        return None, "Description cannot be empty."

    trimmed = description.strip()
    if len(trimmed) > 500:
        return None, "Description cannot exceed 500 characters."

    return trimmed, None


def validate_id(id_str: str) -> tuple[int | None, str | None]:
    """Validate and parse an ID string.

    Args:
        id_str: The ID string to validate.

    Returns:
        Tuple of (parsed_id, None) on success,
        or (None, error_message) on failure.
    """
    if not id_str or not id_str.strip():
        return None, "Please enter a valid number."

    try:
        parsed_id = int(id_str.strip())
    except ValueError:
        return None, "Please enter a valid number."

    if parsed_id < 1:
        return None, "Please enter a valid number."

    return parsed_id, None


def validate_menu_choice(choice: str, max_option: int) -> tuple[int | None, str | None]:
    """Validate a menu choice.

    Args:
        choice: The user's menu choice string.
        max_option: The maximum valid option number.

    Returns:
        Tuple of (parsed_choice, None) on success,
        or (None, error_message) on failure.
    """
    if not choice or not choice.strip():
        return None, f"Invalid choice. Please enter a number between 1 and {max_option}."

    try:
        parsed_choice = int(choice.strip())
    except ValueError:
        return None, f"Invalid choice. Please enter a number between 1 and {max_option}."

    if parsed_choice < 1 or parsed_choice > max_option:
        return None, f"Invalid choice. Please enter a number between 1 and {max_option}."

    return parsed_choice, None
