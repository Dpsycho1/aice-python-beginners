#Simulated messy reg data

raw_name="   kEFAS aYUBA   "
raw_email= " ay.kefas@gmail.com  "
raw_phone="  09036482952 "

#clean the reg data
clean_name=raw_name.strip().title()
clean_email=raw_email.strip().lower()
clean_phone=raw_phone.strip().replace(" ", "")

#Display the cleaned profile
print("STUDENT REGISTRATION PROFILE")
print("="*35)

print(f"Name: {clean_name}")
print(f"Email: {clean_email}")
print(f"Phone: {clean_phone}")

print("="*35)

#validate
if "@" in clean_email:
    print("Email check: Contains @")
else:
    print("Email check: Invalid email")
if len(clean_phone) ==11:
    print("Phone check: Valid length")
else:
    print("Phone check: Invalid length")
