# Interactive Student Registration Form

print("STUDENT REGISTRATION FORM")
print("=" * 35)

full_name = input("Enter your full name: ").strip().title()
country = input("Enter your country: ").strip().title()
age = int(input("Enter your age: "))
email = input("Enter your email address: ").strip().lower()
gpa = float(input("Enter your GPA: "))

print("\nREGISTRATION SUMMARY")
print("=" * 35)

print(f"Full Name: {full_name}")
print(f"Country: {country}")
print(f"Age: {age}")
print(f"Email Address: {email}")
print(f"GPA: {gpa:.2f}")

print("=" * 35)
print("Registration information received successfully.")

