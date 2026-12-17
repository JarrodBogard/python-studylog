# sleep_check.py
# name: str = input("What's your name? ")
# hours_text: str = input("How many hours did you sleep? ")
# hours: float = float(hours_text)
# is_rested: bool = hours >= 7
# print(f"Hi {name}! You slept {hours} hours. Rested: {is_rested}")

topic: str = input("What topic did you study? ")
minutes_input: str = input("How many minutes did you study? ")
minutes_studied: int = int(minutes_input)
hours_studied: float = float(minutes_studied) / 60
focus_rating_input: str = input("How would you rate your focus? (1 to 5): ")
focus_rating: int = int(focus_rating_input)
is_deep_work: bool = minutes_studied >= 60 and focus_rating >= 4

print(f"Logged {minutes_studied} min of {topic} ({round(hours_studied, 2)} hours). Focus: {focus_rating}/5. Deep work: {is_deep_work}.")