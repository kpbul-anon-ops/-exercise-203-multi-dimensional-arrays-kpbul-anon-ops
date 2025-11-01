# CS2_Section_Surname_2QFunWithNumbers.py
# A simple Python program that asks the user for their age,
# calculates the sum of all numbers from 1 up to that age,
# and allows the user to run the program again or exit.

while True:
    # Ask for age input
    while True:
        try:
            age = int(input("Hi there! Please enter your age: "))
            if age < 1:
                print("Please enter a positive number.\n")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.\n")

    # Compute the sum
    total = 0
    for i in range(1, age + 1):
        total += i

    # Display the result
    print(f"The sum of all numbers from 1 to {age} is: {total}\n")

    # Ask if user wants to continue
    again = input("Would you like to enter another age? (yes/no): ").strip().lower()
    if again != "yes":
        print("Program ended. Thank you!")
        break
    print()  # Add a blank line before restarting
"# -exercise-203-multi-dimensional-arrays-kpbul-anon-ops" 
