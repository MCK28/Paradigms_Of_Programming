def seconds_since_midnight(hour, minute, seconds):
    hour_in_secs = hour*3600
    minute_in_secs = minute*60
    return hour_in_secs + minute_in_secs + seconds

def get_grades(model_answers, student_answers):
    student_grades = {
        "Adam": 0,
        "Bob": 0,
        "Carol": 0,
        "Jon": 0,
        "Liz": 0,
        "Marc": 0,
        "Mia": 0,
        "Zia": 0
    }

    # Grade all answers
    for name in student_answers:
        # Grade for one student
        correctCount = 0
        for j in range(len(student_answers[name])):
            if student_answers[name][j] == model_answers[j]:
                correctCount += 1
        student_grades[name] = correctCount
        #print(name, "achieved", correctCount, "correct answers.")
    return student_grades

def sorted_by_grade(grades):
    items = list(grades.items())
    for i in range(len(items)):
        for j in range(0, len(items) - i - 1):
            if items[j][1] > items[j + 1][1]:
                items[j], items[j + 1] = items[j + 1], items[j]
    print("Students sorted by grade:")
    for name, score in items:
        print(name, ":", score)

def int_reverse(num):
    return int(str(num)[::-1])


def is_palindrome(num):
    if num == int_reverse(num):
        return True
    else:
        return False

def display_palindrome(n, max_range):
    palindrome_counter = 0
    output = ""
    for i in range(2, max_range):
        if ex6.is_palindrome(i):
            output += f"{i:5}"
            palindrome_counter += 1
            if palindrome_counter % 10 == 0:
                output += "\n"
            if palindrome_counter == n:
                break
    print(output)