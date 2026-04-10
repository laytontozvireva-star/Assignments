# VARIABLE DISTINCTION
student_mark=int(input("Enter mark : "))

# DISTINCTION
if student_mark >=76 and student_mark<=100:
    print("grade: A - Distinction")
# PASS
elif student_mark >=61 and student_mark<=75:
    print("grade: B - Pass")
# CREDIT
elif student_mark>=51 and student_mark<=60:
    print("grade: C - Credit")
# ALMOST
elif student_mark>=36 and student_mark<=50:
    print("grade: D - Almost")
# FAIL
elif student_mark>=21 and student_mark<=35:
    print("grade: E - fail")
# UNGRADED
elif student_mark>=0 and student_mark<=20:
    print("grade: F - ungraded")
# DID NOT  WRITE
else:
    print("ERROR 1")





bmi=float(input("enter bmi : "))
if bmi <= 18.5:
    print("underweight")
elif 18.5 <= bmi < 25:
    print("normal weight")
elif 25 <= bmi <30:
    print("overweight") 
else:
    print("obese")