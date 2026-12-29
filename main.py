import json
from collections.abc import Sequence

from models import MenuChoice, Session
from stats import (
    average,
    count_deep_work,
    longest_session,
    minutes_to_hours,
    total_minutes_by_topic,
)
from storage import SESSIONS_FILE, load_sessions, save_sessions
from user_input import get_menu_choice, log_session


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


if __name__ == "__main__":
    main()
