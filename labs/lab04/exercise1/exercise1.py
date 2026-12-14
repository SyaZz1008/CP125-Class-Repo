# Lab 04 Exercise 1: Above the Class Average

def count_above_average(marks):
    if len(marks) == 0:
        return 0

    average = sum(marks) / len(marks)
    passed = []

    for item in marks:
        if item > average:
            passed.append(item)
    return passed

marks = []
passed = count_above_average(marks)
print(len(passed))

    
      