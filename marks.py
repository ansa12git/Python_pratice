marks = int(input("Enter your marks: "))

if marks > 90:
    if marks > 100:
     print("Invalid marks")
    else:
       print("Grade: A+")
elif marks >= 80:
    print("Grade: B")
else:
    print("Grade: Below B")