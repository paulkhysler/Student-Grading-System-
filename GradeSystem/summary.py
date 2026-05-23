# ============================================================
#  summary.py
#  Purpose : Handles computing and displaying class-wide
#            statistics including GPA, pass/fail, and
#            subject averages.
# ============================================================

from config      import students, SUBJECTS, PASSING_GRADE   # import shared 2D list and constants
from computation import get_gpa, get_status, get_remarks     # import computation functions
from display     import print_section                        # import display function


def show_summary():                                          # define function to display class-wide statistics
    print_section("Class Summary")                           #   print section title
    print("")

    if len(students) == 0:                                   #   if no records exist,
        print("  No records to summarize.")                  #     notify the user and stop
        return

    total          = len(students)                           #   get the total number of students
    passed         = 0                                       #   initialize passed counter to 0
    failed         = 0                                       #   initialize failed counter to 0
    highest        = get_gpa(students[0])                    #   set initial highest GPA to first student
    lowest         = get_gpa(students[0])                    #   set initial lowest GPA to first student
    gpa_total      = 0                                       #   initialize total GPA accumulator to 0

    for student in students:                                 #   loop through each student
        average   = get_gpa(student)                         #     compute their GPA
        gpa_total = gpa_total + average                      #     add their GPA to the total

        if average >= PASSING_GRADE:                         #     if GPA meets or exceeds passing grade,
            passed = passed + 1                              #       increment passed counter
        else:                                                #     otherwise,
            failed = failed + 1                              #       increment failed counter

        if average > highest:                                #     if this GPA is higher than current highest,
            highest = average                                #       update highest
        if average < lowest:                                 #     if this GPA is lower than current lowest,
            lowest = average                                 #       update lowest

    class_average    = gpa_total / total                     #   compute the class average GPA
    passing_percent  = (passed / total) * 100                #   compute the passing percentage

    print(f"  {'Total Students':<20} : {total}")             #   print total number of students
    print(f"  {'Passed':<20} : {passed}  ({passing_percent:.1f}%)") # print passed count and percentage
    print(f"  {'Failed':<20} : {failed}")                    #   print failed count
    print(f"  {'Class GPA Average':<20} : {class_average:.2f}") #   print class average GPA
    print(f"  {'Highest GPA':<20} : {highest:.2f}")          #   print highest GPA
    print(f"  {'Lowest GPA':<20} : {lowest:.2f}")            #   print lowest GPA

    print("")
    print(f"  {'Subject':<12}  {'Average':>8}  {'Status':<8}  {'Remarks':<18}") # print subject summary header
    print("  " + "─" * 52)                                   #   print divider line
    for index in range(len(SUBJECTS)):                       #   loop through each subject
        subject_total = 0                                    #     initialize subject grade accumulator
        for student in students:                             #     loop through each student
            subject_total = subject_total + student[index + 1] #    add their grade for this subject
        average = subject_total / total                      #     compute the subject average
        print(f"  {SUBJECTS[index]:<12}  {average:>8.2f}  {get_status(average):<8}  {get_remarks(average):<18}") # print subject row
