PASS_MARK = 40


def average(marks):
    return sum(marks) / len(marks)


def result(mark):
    if mark >= PASS_MARK:
        return "Pass"
    return "Fail"