import json
from collections.abc import Sequence
from enum import Enum
from pathlib import Path
from typing import Final, TypedDict

SESSIONS_FILE: Final = Path("sessions.json")

MIN_MINUTES: Final = 1
MAX_MINUTES: Final = 1440
MIN_FOCUS: Final = 1
MAX_FOCUS: Final = 5
DEEP_WORK_MINUTES: Final = 60
DEEP_WORK_FOCUS: Final = 4


class MenuChoice(Enum):
    LOG = "1"
    STATS = "2"
    QUIT = "3"


class Session(TypedDict):
    topic: str
    minutes: int
    focus: int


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


def save_sessions(sessions: Sequence[Session], path: Path) -> None:
    """Write sessions to path as JSON, replacing any existing contents."""
    path.write_text(json.dumps(sessions, indent=2), encoding="utf-8")


def load_sessions(path: Path) -> list[Session]:
    """Load sessions from the JSON file at path, or return [] if the path doesn't exist."""
    if not path.exists():
        return []

    return json.loads(path.read_text(encoding="utf-8"))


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


def main() -> None:
    """Collect study sessions from the user and print summary stats."""

    try:
        sessions = load_sessions(SESSIONS_FILE)
    except json.JSONDecodeError:
        print(f"{SESSIONS_FILE} is damaged. Fix or delete it, then restart StudyLog.")
        return

    while True:
        choice: MenuChoice = get_menu_choice(
            "StudyLog\n1. Log a session\n2. View Stats\n3. Quit\nChoose an option: "
        )

        print()

        if choice == MenuChoice.LOG:
            next_session_number: int = len(sessions) + 1
            sessions.append(log_session(next_session_number))
            save_sessions(sessions, SESSIONS_FILE)
            print("Session logged.")
        elif choice == MenuChoice.STATS:
            print_stats(sessions)
        elif choice == MenuChoice.QUIT:
            print("Goodbye.")
            break

        print()


main()
