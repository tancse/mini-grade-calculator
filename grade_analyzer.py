def process_scores(students):
    result = {}
    for name, scores in students.items():
        avg = round(sum(scores)/len(scores),2)
        result[name] = avg
    return result

def classify_grade(averages):
    grade = {}
    for name, avg in averages.items():
        if avg >= 90 :
            grade[name] = (avg, "A")
        elif avg < 90 and avg >= 75 :
            grade[name] = (avg, "B")
        elif avg < 75 and avg >= 60:
            grade[name] = (avg, "C")
        else:
            grade[name] = (avg, "F")
    return grade

def generate_report(classified, passing_avg=70):
    report = {}
    count = 0
    countpass = 0
    countfail = 0
    for name, (avg, grade) in classified.items():
        if avg >= 70 :
            report[name] = (avg, grade, "PASS")
        else:
            report[name] = (avg, grade, "FAIL")

    print("===== Student Grade Report =====")
    for name, (avg, grade, status) in report.items():
        count += 1
        print(name,"\t| Avg : ", avg, "\t| Grade : ", grade, "\t| Status : ", status)
        if status == "PASS":
            countpass += 1
        else :
            countfail += 1
    return count, countpass, countfail

if __name__== "__main__":
    students = {
        "Alice": [85, 92, 78, 90, 88],
        "Bob":   [70, 65, 80, 75],
        "Clara": [95, 98, 100, 92, 96]
    }
    fun1 = process_scores(students)
    fun2 = classify_grade(fun1)
    count, countp, countf = generate_report(fun2)
    print("================================")
    print("Total Students : ", count, "\nPassed         : ", countp, "\nFailed         : ", countf)




