from collections.abc import Sequence

from models import DEEP_WORK_FOCUS, DEEP_WORK_MINUTES, MAX_FOCUS, MIN_FOCUS, Session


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


def count_deep_work(sessions: Sequence[Session]) -> int:
    """Return how many sessions count as deep work."""
    deep_sessions: list[Session] = [
        session
        for session in sessions
        if is_deep_work(session["minutes"], session["focus"])
    ]
    return len(deep_sessions)


def total_minutes_by_topic(sessions: Sequence[Session]) -> dict[str, int]:
    """Return the total minutes for each topic."""
    totals: dict[str, int] = {}

    for session in sessions:
        totals[session["topic"]] = totals.get(session["topic"], 0) + session["minutes"]
    return totals


def minutes_to_hours(minutes: int) -> float:
    """Convert a positive number of minutes to hours."""

    if minutes <= 0:
        raise ValueError("Minutes must be a positive number.")
    return minutes / 60


def focus_label(focus: int) -> str:
    """Return 'low' (1-2), 'medium' (3), or 'high' (4-5) for a 1-5 focus rating."""
    if not MIN_FOCUS <= focus <= MAX_FOCUS:
        raise ValueError(f"Focus level must be between {MIN_FOCUS} and {MAX_FOCUS}.")

    if focus < 3:
        return "low"

    if focus == 3:
        return "medium"

    return "high"


def is_deep_work(minutes: int, focus: int) -> bool:
    """Return True if the minutes and focus meet DEEP_WORK_MINUTES and DEEP_WORK_FOCUS."""
    return minutes >= DEEP_WORK_MINUTES and focus >= DEEP_WORK_FOCUS
