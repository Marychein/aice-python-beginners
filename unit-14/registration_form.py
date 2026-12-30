
# MINI STUDENT REGISTRATION FORM

print("===== STUDENT REGISTRATION FORM =====")

# Collect student information
name = input("Enter your full name: ").strip().title()
country = input("Enter your country: ").strip().title()
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))

# Display registration summary
print("\n===== REGISTRATION SUMMARY =====")
print(f"Full Name: {name}")
print(f"Country: {country}")
print(f"Age: {age} years")
print(f"GPA: {gpa:.2f}")

print("\nRegistration completed successfully!")

