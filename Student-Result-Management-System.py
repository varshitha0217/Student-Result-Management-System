students = {}

while True:
    print("\n====== STUDENT RESULT MANAGEMENT SYSTEM ======")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Show Topper")
    print("4. Exit")

    choice = int(input("ENTER YOUR CHOICE: "))

    # Add Student
    if choice == 1:
        Roll_No = int(input("ENTER ROLL NUMBER: "))
        Name = input("ENTER STUDENT NAME: ")
        Maths = int(input("MATHS: "))
        Science = int(input("SCIENCE: "))
        English = int(input("ENGLISH: "))

        students[Roll_No] = [Name, Maths, Science, English]

        print("Student Added Successfully!")

    # Search Student
    elif choice == 2:
        Roll = int(input("ENTER ROLL NUMBER TO SEARCH: "))

        if Roll in students:
            print("\nName    :", students[Roll][0])
            print("Maths   :", students[Roll][1])
            print("Science :", students[Roll][2])
            print("English :", students[Roll][3])

            total = (
                students[Roll][1]
                + students[Roll][2]
                + students[Roll][3]
            )

            print("Total Marks:", total)

            percentage = total / 3
            print("Percentage:", percentage)

            if percentage >= 90:
                print("Grade: A")
            elif percentage >= 75:
                print("Grade: B")
            elif percentage >= 60:
                print("Grade: C")
            else:
                print("Grade: D")

        else:
            print("Student Not Found!")

    # Show Topper
    elif choice == 3:
        if len(students) == 0:
            print("No Students Available!")
        else:
            top_marks = 0
            topper = ""

            for i in students:
                total = (
                    students[i][1]
                    + students[i][2]
                    + students[i][3]
                )

                if total > top_marks:
                    top_marks = total
                    topper = students[i][0]

            print("\nTopper:", topper)
            print("Marks:", top_marks)

    # Exit
    elif choice == 4:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")