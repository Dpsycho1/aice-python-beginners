# Interactive Age Calculator

from datetime import datetime

age = int(input("Please enter your current age: "))

current_year = datetime.now().year
estimated_birth_year = current_year - age

print("\nAGE CALCULATION REPORT")
print("=" * 30)
print(f"Your current age: {age}")
print(f"Current year: {current_year}")
print(f"Your estimated birth year: {estimated_birth_year}")

years_to_40 = 40 - age

if years_to_40 > 0:
    print(f"Years until you turn 40: {years_to_40}")
elif years_to_40 == 0:
    print("You are 40 years old this year!")
else:
    print(f"You turned 40 approximately {-years_to_40} years ago.")

