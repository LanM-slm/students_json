import json

def load_json():
    with open('students.json', 'r', encoding='utf-8') as f:
        listt = json.load(f)
    return listt

def save_student():
    #Добавляем студента с его основными предметами и оценками 
    list_students = load_json()
    with open('students.json', 'w', encoding='utf-8') as f:
        student_name = input('Enter a name: ').title()
        student_sub = input('Enter 2 main subjects: ').title()
        student_grade = input('Enter grades of that subjects: ')
        student_subj = list(student_sub.split())
        student_grades = list(map(int, student_grade.split()))
        dict_student = {}
        student_dict_grade = {}
        student_dict_grade[student_subj[0]] = student_grades[0]
        student_dict_grade[student_subj[1]] = student_grades[1]
        dict_student['name'] = student_name
        dict_student['grade'] = student_dict_grade
        list_students.append(dict_student)
        print('Student is added!')
        json.dump(list_students, f, indent=2)

def update_stud():
    #Обновляем оценки студента
    with open('students.json', 'a', encoding='utf-8') as f:
        name_update = input('Enter a name of student: ').title()
        sub_update = input('Enter a subject whose grade you want to update: ').title()
        grade_update = int(input('Enter a grade: '))
        list_students = load_json()
        for student in list_students:
            if student['name'] == name_update:
                if sub_update in student['grade']:
                    student['sub_update'] = grade_update
                    print('Grade is update!')
            else:
                print('Student name is missing')
                break

def add_stud():
    #Добавлям предмет и оценку
    list_students = load_json()
    name_add = input('Enter a name of student: ').title()
    sub_add = input('Enter a subject: ').title()
    grade_add = int(input('Enter a grade: '))
    found = False
    for student in list_students:
        if student['name'] == name_add:
            found = True
            if len(student['grade']) >= 3:
                print('Count of subjects is full!')
                break
            if sub_add in student['grade']:
                print('This subject already exists!')
                break
            student['grade'][sub_add] = grade_add
            print('Grade is added!')
            break
    if not found:
        print('Student name is missing')
    with open('students.json', 'w', encoding='utf-8') as f:
        json.dump(list_students, f, indent=2)

def data_stud():
    #Просматриваем данные студента
    student_data = input('Enter a name of student: ').title()
    list_students = load_json()
    for student in list_students:
        if student_data == student['name']:
            return student
        return 'Not found'

def avg_class():
    avg_list = []
    list_students = load_json()
    for student in list_students: 
        subs = student['grade']
        for v in subs.values():
            avg_list.append(v)

    avg = sum(avg_list) // len(avg_list)
    return 'Average score of class', avg
    
add_student = input("Do you want to add a student? ").lower()
if add_student == 'yes':
    save_student()
update_student = input('Do you want to update or add grades? ').lower()
if update_student == 'update':
    update_stud()
elif update_student == 'add':
    add_stud()
data_question = input('Do you want to view student data? ').lower()
if data_question == 'yes':
    print(data_stud())
avg_of_class = input('Do you want to view average score of class? ').lower()
if avg_of_class == 'yes':
    print(avg_class())


        
