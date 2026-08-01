# Day 1 Python Project
# Student Information System

def check_age(age):
    if age >= 18:
        return "Adult"
    else:
        return "Minor"


def display_subjects(subjects):
    print("\nYour Subjects:")
    for subject in subjects:
        print("-", subject)


print("===== Student Information System =====")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")

subjects = []

print("\nEnter 3 favorite subjects")

for i in range(3):
    subject = input(f"Subject {i+1}: ")
    subjects.append(subject)

status = check_age(age)

print("\n========== RESULT ==========")
print("Name :", name)
print("Age :", age)
print("City :", city)
print("Status :", status)

display_subjects(subjects)

print("\nThank you for using this program!")