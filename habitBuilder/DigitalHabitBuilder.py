# Digital Habit Builder
# Simple console-based project

habits = {}

def add_habit():
    habit = input("Enter habit name (e.g., Reading): ")
    if habit not in habits:
        habits[habit] = {"streak": 0, "completed_days": 0}
        print("Habit added successfully.")
    else:
        print("Habit already exists.")

def mark_habit():
    habit = input("Enter habit name to mark as done: ")
    if habit in habits:
        habits[habit]["streak"] += 1
        habits[habit]["completed_days"] += 1
        print("Habit marked as done today.")
    else:
        print("Habit not found.")

def show_streak():
    print("\nHabit Streaks:")
    for habit in habits:
        print(habit, "→", habits[habit]["streak"], "days")

def weekly_report():
    print("\nWeekly Progress Report:")
    for habit in habits:
        print(habit, "completed",
              habits[habit]["completed_days"], "days this week")

while True:
    print("\n=== Digital Habit Builder ===")
    print("1. Add new habit")
    print("2. Mark habit as done")
    print("3. Show habit streak")
    print("4. Weekly progress report")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_habit()
    elif choice == "2":
        mark_habit()
    elif choice == "3":
        show_streak()
    elif choice == "4":
        weekly_report()
    elif choice == "5":
        print("Keep building good habits! 😊")
        break
    else:
        print("Invalid choice. Try again.")
