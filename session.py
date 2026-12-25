from collections.abc import Sequence
from typing import TypedDict


class Session(TypedDict):
    topic: str
    minutes: int
    focus: int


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


def log_session(session_number: int) -> Session:
    """Ask for one study session's details and return a Session object with those details."""
    topic: str = input(f"What topic did you study in session {session_number}? ")

    minutes_input: str = input(
        f"How many minutes did you study in session {session_number}? "
    )
    minutes_studied: int = int(minutes_input)

    focus_input: str = input(
        f"How would you rate your focus in session {session_number}? (1 to 5): "
    )
    focus: int = int(focus_input)

    return {"topic": topic, "minutes": minutes_studied, "focus": focus}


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


def print_stats(sessions: Sequence[Session]) -> None:
    """Print total, average, and longest minutes, deep-work count, and minutes per topic."""
    session_count: int = len(sessions)

    if session_count == 0:
        print("No sessions logged yet.")
        return

    minutes_list: list[int] = [session["minutes"] for session in sessions]
    deep_work_sessions: int = count_deep_work(sessions)
    minutes_by_topic: dict[str, int] = total_minutes_by_topic(sessions)

    total_minutes: int = sum(minutes_list)
    average_minutes: float = average(minutes_list)
    total_hours: float = minutes_to_hours(total_minutes)
    longest: int = longest_session(minutes_list)

    session_word: str = "session" if session_count == 1 else "sessions"

    print(
        f"Logged {session_count} {session_word}. Total: {total_minutes} min ({round(total_hours, 2)} hours). Average: {round(average_minutes, 2)} min. Longest: {longest} min."
    )

    print(f"Deep work sessions: {deep_work_sessions}")

    print("Minutes by topic:")
    for topic, minutes in minutes_by_topic.items():
        print(f"  {topic}: {minutes}")


def main() -> None:
    """Collect study sessions from the user and print summary stats."""

    sessions: list[Session] = []

    while True:
        choice: str = input(
            "StudyLog\n1. Log a session\n2. View Stats\n3. Quit\nChoose an option: "
        ).strip()

        print()

        if choice == "1":
            next_session_number: int = len(sessions) + 1
            sessions.append(log_session(next_session_number))
            print("Session logged.")
        elif choice == "2":
            print_stats(sessions)
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Enter 1, 2, or 3.")
        print()


main()
