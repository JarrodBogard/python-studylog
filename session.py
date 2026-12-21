def minutes_to_hours(minutes: int) -> float:
    """Convert a postive number of minutes to hours."""

    if minutes <= 0:
        raise ValueError("Minutes must be a positive number.")
    return minutes / 60


def focus_label(focus: int) -> str:
    """Return 'low' (1-2), 'medium' (3), or 'high' (4-5) for a 1-5 focus rating."""
    if not 1 <= focus <= 5:
        raise ValueError("Focus level must be between 1 and 5.")

    if focus < 3:
        return "low"

    if focus == 3:
        return "medium"

    return "high"


def is_deep_work(minutes: int, focus: int) -> bool:
    """Return True if the session lasted at least 60 minutes with a focus of 4 or higher."""
    return minutes >= 60 and focus >= 4


def main() -> None:
    """Ask for one study session's details and print a summary of it."""
    topic: str = input("What topic did you study? ")

    minutes_input: str = input("How many minutes did you study? ")
    minutes_studied: int = int(minutes_input)

    hours_studied: float = minutes_to_hours(minutes_studied)
    focus_input: str = input("How would you rate your focus? (1 to 5): ")
    focus: int = int(focus_input)

    focus_level: str = focus_label(focus)

    was_deep_work: bool = is_deep_work(minutes_studied, focus)

    print(
        f"Logged {minutes_studied} min of {topic} ({round(hours_studied, 2)} hours). Focus: {focus}/5 ({focus_level}). Deep work: {was_deep_work}."
    )


main()
