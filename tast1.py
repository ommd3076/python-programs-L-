name = input("Enter full name: ").strip().title()
title = input("Enter job title: ").strip().capitalize()
company = input("Enter company name: ").strip().title()
email = input("Enter email: ").strip().lower()

if "@" in email and (".com" in email or ".in" in email):
    print("Email is valid")
else:
    print("Email is invalid")

print("================================")
print(f"Name: {name}")
print(f"Job Title: {title}")
print(f"Company: {company}")
print(f"Email: {email}")
print("================================")
