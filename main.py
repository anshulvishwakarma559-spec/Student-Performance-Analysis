student = [
    {
        "roll_number": "0173CD241012",
        "name": "Anshul Vishwakarma",
        "branch": "Computer Science - Data Science",
        "python": 90,
        "sql": 60,
        "excel": 70,
        "power_bi": 78
    },
    {
        "roll_number": "0173CD241021",
        "name": "Hemant Ahirwar",
        "branch": "Computer Science - Data Science",
        "python": 56,
        "sql": 69,
        "excel": 80,
        "power_bi": 20 
    },
    {
        "roll_number": "0173CD251011",
        "name": "Anshu Vishwakarma",
        "branch": "Computer Science - Data Science",
        "python": 70,
        "sql": 79,
        "excel": 32,
        "power_bi": 90
    },
    {
        "roll_number": "0173CD241009",
        "name": "Anand Kumar Rai",
        "branch": "Computer Science - Data Science",
        "python": 80,
        "sql": 40,
        "excel": 28,
        "power_bi": 44
    },
    {
        "roll_number": "0173CD231083",
        "name": "Khushi Mehra",
        "branch": "Computer Science",
        "python": 30,
        "sql": 70,
        "excel": 80,
        "power_bi": 75
    },
    {
        "roll_number": "0173CD251056",
        "name": "Shourya Lakhera",
        "branch": "Computer Science - Data Science",
        "python": 73,
        "sql": 5,
        "excel": 38,
        "power_bi": 90
        }
]

print("="*40) #for underlines

#Total Marks
def total_marks(students):
    total = students["python"]+ students["sql"]+ students["excel"]+ students["power_bi"]
    return total
print("Total Marks:")
print("Anshul Vishwakarma ",total_marks(student[0]))
print("Hemant Ahirwar ",total_marks(student[1]))
print("Anshu Vishwakarma ",total_marks(student[2]))
print("Anand Kumar Rai ",total_marks(student[3]))
print("Khushi Mehra ",total_marks(student[4]))
print("Shourya Lakhera ",total_marks(student[5]))

print("="*40)

#Average Marks
def average_marks(students):
    total = total_marks(students)
    return total/4
print("Average Marks:")
print("Anshul Vishwakarma ",average_marks(student[0]))
print("Hemant Ahirwar ",average_marks(student[1]))
print("Anshu Vishwakarma ",average_marks(student[2]))
print("Anand Kumar Rai ",average_marks(student[3]))
print("Khushi Mehra ",average_marks(student[4]))
print("Shourya Lakhera",average_marks(student[5]))

print("="*40)

# Marks in Percent
def marks_in_percent(students):
    percent = (total_marks(students) / 400) * 100
    return round(percent, 2)
print("Marks in Percent:")
print("Anshul Vishwakarma ",marks_in_percent(student[0]))
print("Hemant Ahirwar ",marks_in_percent(student[1]))
print("Anshu Vishwakarma ",marks_in_percent(student[2]))
print("Anand Kumar Rai ",marks_in_percent(student[3]))
print("Khushi Mehra ",marks_in_percent(student[4]))
print("Shourya Lakhera",marks_in_percent(student[5]))

print("="*40)

#Student Reesult
def check_result(students):
    if students["python"] >= 35:
        print("Pass")
    else:
        print("Fail")

    if students["sql"] >= 35:
        print("Pass")
    else:
        print("Fail")

    if students["excel"] >= 35:
        print("Pass")
    else:
        print("Fail")

    if students["power_bi"] >= 35:
        print("Pass")
    else:
        print("Fail")
    if (students["python"] >= 35 and
        students["sql"] >= 35 and
        students["excel"] >= 35 and
        students["power_bi"] >= 35):
        return "Overall Pass"
    else:
        return "Overall Fail"
    
#Grade
def grade(students):
    subjects = ["python", "sql", "excel", "power_bi"]

    for subject in subjects:
        marks = students[subject]

        if marks > 90:
            print(subject, ": A++")
        elif marks > 80:
            print(subject, ": A")
        elif marks > 70:
            print(subject, ": B+")
        elif marks > 60:
            print(subject, ": B")
        elif marks > 50:
            print(subject, ": C+")
        elif marks > 44:
            print(subject, ": C")
        elif marks >= 35:
            print(subject, ": D")
        else:
            print(subject, ": Fail")

    return "Grade Generated"

#Menu
for i in student:
    print("="*40)
    print("Student Performance Record")
    print("="*40)

    print("Student Roll no. :", i["roll_number"])
    print("Student Name :", i["name"])
    print("Student Branch :", i["branch"])

    print('Student Total Marks :', total_marks(i))
    print("Student Average Marks :", average_marks(i))
    print("Student Marks in percentage % :", marks_in_percent(i))

    print("Student Result :", check_result(i))
    print("Student Grade :", grade(i))
    
    
