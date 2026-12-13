from datetime import datetime

MAX_TITLE_LENGTH = 100
MAX_DESCRIPTION_LENGTH = 500


def validate_task_title(title):
    """Return True if the title is valid, otherwise raise ValueError."""
    if not isinstance(title, str):
        raise ValueError("Title must be text.")
    title = title.strip()
    if len(title) == 0:
        raise ValueError("Title cannot be empty.")
    if len(title) > MAX_TITLE_LENGTH:
        raise ValueError(f"Title cannot be longer than {MAX_TITLE_LENGTH} characters.")
    return True


def validate_task_description(description):
    """Return True if the description is valid, otherwise raise ValueError."""
    if not isinstance(description, str):
        raise ValueError("Description must be text.")
    description = description.strip()
    if len(description) == 0:
        raise ValueError("Description cannot be empty.")
    if len(description) > MAX_DESCRIPTION_LENGTH:
        raise ValueError(
            f"Description cannot be longer than {MAX_DESCRIPTION_LENGTH} characters."
        )
    return True


def validate_due_date(due_date):
    """Return True if the date is a real date in YYYY-MM-DD format, otherwise raise ValueError."""
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
    except (AttributeError, ValueError):
        raise ValueError("Due date must be a real date in YYYY-MM-DD format.") from None
    return True