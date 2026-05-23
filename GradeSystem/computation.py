# ============================================================
#  computation.py
#  Purpose : Handles GPA calculation, pass/fail status,
#            and grade remarks.
# ============================================================

from config import PASSING_GRADE                             # import the passing grade constant


def get_gpa(student):                                        # define function to compute GPA from a student row
    total = student[1] + student[2] + student[3] + student[4] #   add all 4 subject grades together
    return total / 4                                         #   divide by 4 to get the average GPA


def get_status(grade):                                       # define function to determine pass or fail status
    if grade >= PASSING_GRADE:                               #   if the grade meets or exceeds the passing grade,
        return "PASSED"                                      #     return "PASSED"
    return "FAILED"                                          #   otherwise return "FAILED"


def get_remarks(grade):                                      # define function to return remarks based on grade
    if grade >= 90:                                          #   if grade is 90 or above,
        return "Excellent"                                   #     return "Excellent"
    elif grade >= 85:                                        #   if grade is 85 or above,
        return "Very Good"                                   #     return "Very Good"
    elif grade >= 80:                                        #   if grade is 80 or above,
        return "Good"                                        #     return "Good"
    elif grade >= 75:                                        #   if grade is 75 or above,
        return "Satisfactory"                                #     return "Satisfactory"
    elif grade >= 60:                                        #   if grade is 60 or above,
        return "Needs Improvement"                           #     return "Needs Improvement"
    return "Poor"                                            #   otherwise return "Poor"
