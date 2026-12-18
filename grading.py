#Students grading system

marks=int(input("Enter your marks: "))

if marks>=90:
    if marks>100:
        print("Invalid Marks!")
    else:
        print("Grade A+")
    
elif marks>=80:
    print("Grade A")

elif marks>=70:
    print("Grade B")

elif marks>=50:
    print("Grade C")

else:
    print("You failed!")