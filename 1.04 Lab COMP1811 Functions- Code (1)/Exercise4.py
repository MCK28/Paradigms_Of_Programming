# The program checks student answers to an exam quiz against the model answers,
# and outputs how many correct answers each student achieved.

# Students' answers to exam questions
student_answers = {
    "Adam": ['A', 'B', 'A', 'C', 'C', 'D', 'A', 'D', 'A', 'E'],
    "Bob": ['D', 'B', 'A', 'B', 'C', 'A', 'C', 'D', 'A', 'E'],
    "Carol": ['A', 'C', 'D', 'A', 'C', 'B', 'C', 'D', 'A', 'E'],
    "Jon": ['C', 'B', 'A', 'E', 'D', 'C', 'A', 'D', 'A', 'E'],
    "Liz": ['A', 'B', 'A', 'C', 'A', 'E', 'D', 'E', 'A', 'E'],
    "Marc": ['A', 'C', 'D', 'C', 'C', 'D', 'A', 'D', 'A', 'E'],
    "Mia": ['B', 'B', 'E', 'C', 'A', 'D', 'A', 'D', 'A', 'E'],
    "Zia": ['E', 'B', 'E', 'C', 'A', 'E', 'C', 'E', 'A', 'E']
}

# Key to the questions
model_answers = ['A', 'C', 'D', 'C', 'A', 'D', 'A', 'D', 'A', 'E']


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

    for name in student_answers:
        correctCount = 0
        for j in range(len(student_answers[name])):
            if student_answers[name][j] == model_answers[j]:
                correctCount += 1
        student_grades[name] = correctCount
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

def main():
    grades = get_grades(model_answers, student_answers)
    print("Grades per student:", grades)
    sorted_by_grade(grades)

if __name__ == "__main__":
    main()
