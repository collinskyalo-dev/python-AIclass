#def greet():
#    print("hello world")

#def welcome_user(name):
#    print(f"Welcome, {name}!")

#Excersices
#Student Admission checker

age = int(input("Enter your age:"))
has_kcse = input("Have you sat for K.C.S.E? (yes/no):").lower() == "yes"
min_grade = input("What was your minimum grade?").upper()

is_eligible_age =(age) >= 18
has_qualification = has_kcse and min_grade in ["A", "A-", "B+", "B", "B-", "C+", "C"]

print(min_grade)
print(f"\nAge Eligibility: {is_eligible_age}")
print(f"Academic qualification: {has_qualification}")
print(f"Admitted: {is_eligible_age and has_qualification}")