name = "Shivam Tyagi"
roll_no = "R17234512"
sap_id = "590020968"
sem = 1
course = "B.Tech. CSE AI&ML"

# Scan marks
pds = float(input("Enter marks for PDS: "))
python = float(input("Enter marks for Python: "))
AIML = float(input("Enter marks for AIML: "))
DE = float(input("Enter marks for DE: "))
phys = float(input("Enter marks for Physics: "))

# Calculations
total = pds + python + AIML + DE + phys
percentage = total / 5
cgpa = percentage / 10

# Grade Logic
if 9.1 <= cgpa <= 10:
    grade = "O (Outstanding)"
elif 8.1 <= cgpa <= 9:
    grade = "A+"
elif 7.1 <= cgpa <= 8:
    grade = "A"
elif 6.1 <= cgpa <= 7:
    grade = "B+"
elif 5.1 <= cgpa <= 6:
    grade = "B"
elif 3.5 <= cgpa <= 5:
    grade = "C+"
else:
    grade = "F"

# Print Grade Sheet
print("\n" + "="*40)
print(f"Sample Gradesheet")
print(f"Name: {name}")
print(f"Roll Number: {roll_no}\tSAPID: {sap_id}")
print(f"Sem: {sem}\t\t\tCourse: {course}")
print("-" * 40)
print(f"Subject Name: Marks")
print(f"PDS: \t\t{pds}")
print(f"Python: \t{python}")
print(f"AIML: \t{AIML}")
print(f"DE: \t{DE}")
print(f"Physics: \t{phys}")
print("-" * 40)
print(f"Percentage: {percentage}%")
print(f"CGPA: {cgpa}")
print(f"Grade: {grade}")
print("="*40)
