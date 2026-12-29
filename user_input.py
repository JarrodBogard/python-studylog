from models import MAX_FOCUS, MAX_MINUTES, MIN_FOCUS, MIN_MINUTES, MenuChoice, Session


def get_text(prompt: str) -> str:
    """Ask until user enters non-blank text."""
    if not prompt:
        raise ValueError("A valid prompt must be provided.")
    while True:
        text: str = input(prompt).strip()
        if not text:
            print("No response provided. Try again.")
            continue
        return text


def get_int(prompt: str, min_value: int, max_value: int) -> int:
    """Ask until the user enters a whole number from min_value to max_value."""

    if min_value > max_value:
        raise ValueError("Minimum value cannot be greater than maximum value.")
    while True:
        raw: str = input(prompt).strip()
        try:
            value: int = int(raw)
        except ValueError:
            print(f"'{raw}' isn't a whole number.")
            continue
        if not min_value <= value <= max_value:
            print(f"Enter a value from {min_value} to {max_value}.")
        else:
            return value


def get_menu_choice(prompt: str) -> MenuChoice:
    """Ask until the user picks a valid menu option, then return it as a MenuChoice."""

    if not prompt:
        raise ValueError("A valid prompt must be provided.")
    while True:
        raw: str = input(prompt).strip()
        try:
            choice: MenuChoice = MenuChoice(raw)
        except ValueError:
            print()
            print(f"'{raw}' is not a valid option. Try again.")
            print()
        else:
            return choice


def log_session(session_number: int) -> Session:
    """Ask for one study session's details and return a Session object with those details."""
    topic: str = get_text(f"What topic did you study in session {session_number}? ")

    minutes_studied: int = get_int(
        f"How many minutes did you study in session {session_number}? ",
        MIN_MINUTES,
        MAX_MINUTES,
    )

    focus: int = get_int(
        f"How would you rate your focus in session {session_number}? ({MIN_FOCUS} to {MAX_FOCUS}): ",
        MIN_FOCUS,
        MAX_FOCUS,
    )

    return {"topic": topic, "minutes": minutes_studied, "focus": focus}
