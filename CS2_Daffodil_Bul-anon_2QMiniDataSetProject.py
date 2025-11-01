import numpy as np

# A family's drinking water usage in a week
# Rows = Family Members, Columns = Days
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
family_members = ["Dad", "Mom", "Brother", "Sister"]

water_intake = np.array([
    [3540, 3290, 3300, 3350, 3400, 3140, 3480],  # Dad
    [2900, 1980, 2450, 2710, 2100, 2320, 2890],  # Mom
    [3830, 3780, 3910, 3580, 3240, 3680, 3840],  # Brother
    [2810, 2910, 2750, 2700, 2720, 2890, 2820]   # Sister
])

while True:
    print("\n[1] Print all data")
    print("[2] Select family member")
    print("[3] Update data")
    print("[4] Summarize data")
    print("[5] Exit")
    
    choice = int(input("Enter choice: "))

    if choice == 1:
        print("\nWEEKLY WATER USAGE (ml):")
        for i in range(len(family_members)):
            print(f"{family_members[i]:<10} - {water_intake[i]}")

    elif choice == 2:
        print()
        for i, member in enumerate(family_members):
            print(f"[{i}] {member}")
        member_choice = int(input("Enter choice: "))
        print(f"\n{family_members[member_choice]} - {water_intake[member_choice]}")

    elif choice == 3:
        print()
        for i, member in enumerate(family_members):
            print(f"[{i}] {member}")
        member_choice = int(input("Select family member: "))
        for j, day in enumerate(days):
            print(f"[{j}] {day}")
        day_choice = int(input("Select day to update: "))
        new_value = int(input("Enter new water intake (ml): "))
        water_intake[member_choice][day_choice] = new_value
        print(f"Updated {family_members[member_choice]}'s {days[day_choice]} intake to {new_value} ml.")

    elif choice == 4:
        print("\nWEEKLY SUMMARY (BONUS):")
        for i in range(len(family_members)):
            total = np.sum(water_intake[i])
            avg = np.mean(water_intake[i])
            minimum = np.min(water_intake[i])
            maximum = np.max(water_intake[i])
            spending = total / 50  # 1 PHP = 50 ml
            print(f"{family_members[i]:<10} - Total: {total} ml | Avg: {avg:.1f} | Min: {minimum} | Max: {maximum} | Spending: {spending:.2f} PHP")

        family_total = np.sum(water_intake)
        print(f"\nFamily Total: {family_total} ml per week | Family Spending: {family_total/50:.2f} PHP")

    elif choice == 5:
        print("\nExiting program... Stay hydrated! 💧")
        break

    else:
        print("Invalid choice. Try again.")

# 5. Reflection
# a. What did you learn from this activity?
# I learned how to use NumPy arrays to organize and summarize data efficiently.
# It showed me how arrays can store information for multiple people or categories
# and make it easy to calculate totals, averages, minimums, and maximums.

# b. How can you apply what you learned in real life?
# I can apply this by tracking real data such as water usage, expenses, or time spent on activities.
# Using arrays helps analyze patterns and make better decisions for saving resources and improving habits.

