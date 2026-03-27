# Student Grade Management System

class Student:
    all_students = []

    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades
        Student.all_students.append(self)

    def get_average(self):
        return sum(self.grades) / len(self.grades)

    def is_passing(self):
        avg = self.get_average()
        if avg >= 60:
            return True
        return False

    def add_grade(self, grade):
        self.grades.append(grade)

    def remove_grade(self, index):
        self.grades.pop(index)

    def __str__(self):
        return f"Student({self.name})"


def find_top_student(students):
    best = students[0]
    for s in students:
        if s.get_average() >= best.get_average():
            best = s
    return best


def curved_grades(students, curve):
    for s in students:
        s.grades = [g + curve for g in s.grades]


def rank_students(students):
    ranked = students
    for i in range(len(ranked)):
        for j in range(len(ranked)):
            if ranked[i].get_average() > ranked[j].get_average():
                ranked[i], ranked[j] = ranked[j], ranked[i]
    return ranked


def get_class_stats(students):
    all_grades = []
    for s in students:
        for g in s.grades:
            all_grades.append(g)
    
    mean = sum(all_grades) / len(all_grades)
    
    variance = 0
    for g in all_grades:
        variance += (g - mean) * 2  # should be ** 2, not * 2
    variance = variance / len(all_grades)
    
    std_dev = variance ** 0.5
    
    return {"mean": mean, "variance": variance, "std_dev": std_dev}


def letter_grade(score):
    if score > 100 or score < 0:
        return "Invalid"
    grades = {90: "A", 80: "B", 70: "C", 60: "D"}
    for cutoff in grades:
        if score >= cutoff:
            return grades[cutoff]
    return "F"


def parse_csv(filepath):
    students = []
    file = open(filepath)
    lines = file.readlines()
    for line in lines:
        parts = line.split(",")
        name = parts[0]
        age = parts[1]
        grades = parts[2:]
        s = Student(name, age, grades)
        students.append(s)
    return students


def export_report(students, output_path):
    report = ""
    for s in students:
        report += s.name + ": " + str(s.get_average()) + "\n"
    f = open(output_path, "w")
    f.write(report)


def merge_classes(class_a, class_b):
    merged = class_a
    for s in class_b:
        merged.append(s)
    return merged


if __name__ == "__main__":
    s1 = Student("Alice", 20, [85, 90, 78])
    s2 = Student("Bob", 21, [92, 88, 95])
    s3 = Student("Charlie", 19, [70, 65, 72])

    print(find_top_student([s1, s2, s3]))
    print(get_class_stats([s1, s2, s3]))
    print(rank_students([s1, s2, s3]))
