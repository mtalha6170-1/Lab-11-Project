student_name = input("Enter your Name: ")
m1 = int(input("Enter marks of subject 1 (0-100): "))
m2 = int(input("Enter marks of subject 2 (0-100): "))
m3 = int(input("Enter marks of subject 3 (0-100): "))

marks = [m1, m2, m3]

total = sum(marks)
average = total/3

if average >=80:
     grade = "A"
elif average >= 70:
    grade = "B"
elif average >=60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print("Name:", student_name)
print("Marks:", marks)
print("Total:", total)
print("Average:", average)
print("Grade:", grade)
