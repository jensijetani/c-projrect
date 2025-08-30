
print("Welcome to the Student Data Organizer!")

# main list to store student dictionaries
student_list = []  # mutable

while True:
    print("\nSelect an option:")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Information")
    print("4. Delete Student")
    print("5. Display Subjects Offered")
    print("6. Exit")

    pick = input("Enter your choice: ")

    if pick == "1":
        print("\nEnter student details:")

        sid = int(input("Student ID: "))
        sname = input("Name: ")
        sage = int(input("Age: "))
        sgrade = input("Grade: ")
        sdob = input("Date of Birth (YYYY-MM-DD): ")
        sub_line = input("Subjects (comma-separated): ")

        # tuple for unchangeable details
        id_dob = (sid, sdob)  # immutable

        # set for subjects to remove duplicates, store list in dict for order
        subj_set = set([part.strip() for part in sub_line.split(",") if part.strip()])
        subj_list = list(subj_set)

        # dictionary per student
        record = {
            "key": id_dob,
            "name": sname,
            "age": sage,
            "grade": sgrade,
            "subjects": subj_list
        }

        student_list.append(record)  # list is mutable
        print("\nStudent added successfully!")

    elif pick == "2":
        print("\n--- Display All Students ---")
        if len(student_list) == 0:
            print("No records yet.")
        else:
            for rec in student_list:
                sid_show, dob_show = rec["key"]
                # f-string formatting
                print(f"Student ID: {sid_show} | Name: {rec['name']} | Age: {rec['age']} | Grade: {rec['grade']} | DOB: {dob_show} | Subjects: {', '.join(rec['subjects'])}")

    elif pick == "3":
        if len(student_list) == 0:
            print("\nNo data to update.")
            continue
        look_id = int(input("Enter Student ID to update: "))
        found = False
        for rec in student_list:
            if rec["key"][0] == look_id:
                found = True
                print("1. Update Age")
                print("2. Update Subjects")
                ch = input("Choose field: ")
                if ch == "1":
                    new_age = int(input("New Age: "))
                    rec["age"] = new_age
                    print("Age updated.")
                elif ch == "2":
                    new_sub = input("New subjects (comma-separated): ")
                    rec["subjects"] = list(set([x.strip() for x in new_sub.split(",") if x.strip()]))
                    print("Subjects updated.")
                else:
                    print("No change.")
                break
        if not found:
            print("Student not found.")

    elif pick == "4":
        if len(student_list) == 0:
            print("\nNo data to delete.")
            continue
        del_id = int(input("Enter Student ID to delete: "))
        idx = -1
        for i in range(len(student_list)):
            if student_list[i]["key"][0] == del_id:
                idx = i
                break
        if idx == -1:
            print("Student not found.")
        else:
            del student_list[idx]   # using del keyword
            print("Student deleted.")
    elif pick == "5":
        all_subjects = set()
        for r in student_list:
            for s in r["subjects"]:
                all_subjects.add(s)
        if len(all_subjects) == 0:
            print("\nNo subjects yet.")
        else:
            print("\nSubjects Offered (unique):", ", ".join(sorted(all_subjects)))
    elif pick == "6":
        print("Thank you for using the Student Data Organizer. Goodbye!")
        break
    else:
        print("Invalid option. Try again.")
