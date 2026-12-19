has_student_id = True
score = 75

if has_student_id:
    if score >= 75:
        print("Certificate approved")
    else:
        print("Student didn't pass")
else:
    print("Student Id is required")
