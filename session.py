from collections.abc import Sequence


def minutes_to_hours(minutes: int) -> float:
    """Convert a positive number of minutes to hours."""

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


def log_session() -> None:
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


def average(nums: Sequence[float]) -> float:
    """Return the average of the values in nums."""
    if not nums:
        raise ValueError("There are no numbers to average.")
    return sum(nums) / len(nums)


def longest_session(minutes_list: Sequence[int]) -> int:
    """Return the longest session recorded in minutes_list, which must not be empty."""
    if not minutes_list:
        raise ValueError("Minutes list is empty.")

    return max(minutes_list)


def main() -> None:
    number_of_sessions: int = int(input("How many study sessions did you have? "))

    minutes_list: list[int] = []

    for i in range(number_of_sessions):
        minutes: int = int(input(f"How many minutes for session {i + 1}? "))
        minutes_list.append(minutes)

    total: int = sum(minutes_list)
    average_minutes: float = average(minutes_list)
    total_hours: float = minutes_to_hours(total)
    longest: int = longest_session(minutes_list)

    print(
        f"Logged {number_of_sessions} sessions. Total: {total} min ({round(total_hours, 2)} hours). Average: {round(average_minutes, 2)} min. Longest: {longest} min."
    )


main()
