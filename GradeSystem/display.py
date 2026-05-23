# ============================================================
#  display.py
#  Purpose : Handles all print/display functions for
#            headers, tables, dividers, and breakdowns.
# ============================================================

from config      import FILE_NAME, PASSING_GRADE, SUBJECTS  # import constants
from computation import get_gpa, get_status, get_remarks     # import computation functions


def print_header():                                          # define function to print the system header banner
    print("")
    print("  ╔══════════════════════════════════════╗")
    print("  ║    STUDENT GRADE MANAGEMENT SYSTEM   ║")
    print("  ╠══════════════════════════════════════╣")
    print(f"  ║  Passing Grade : {PASSING_GRADE}                  ║")  # show passing grade
    print(f"  ║  Subjects      : Math, Eng, Sci, Fil ║")
    print(f"  ║  Records File  : {FILE_NAME:<20}║")          # show file name
    print("  ╚══════════════════════════════════════╝")


def print_section(title):                                    # define function to print a section title
    print("")
    print(f"  ┌─ {title.upper()} {'─' * (40 - len(title))}┐") #   print the title in uppercase with border


def print_divider():                                         # define function to print a horizontal divider line
    print("  " + "─" * 102)                                  #   print 102 dashes to match the table width


def print_table_header():                                    # define function to print the grade table header
    print_divider()                                          #   print top divider line
    print(f"  {'#':<4}  {'Name':<22}  {'Math':>6}  {'English':>7}  {'Science':>7}  {'Filipino':>8}  {'GPA':>6}  {'Status':<8}  {'Remarks':<18}") # print column labels
    print_divider()                                          #   print bottom divider line


def print_student_row(number, student):                      # define function to print one student row in the table
    average = get_gpa(student)                               #   compute the student's GPA
    status  = get_status(average)                            #   get pass or fail status
    remark  = get_remarks(average)                           #   get remarks based on GPA
    print(f"  {number:<4}  {student[0]:<22}  {student[1]:>6.1f}  {student[2]:>7.1f}  {student[3]:>7.1f}  {student[4]:>8.1f}  {average:>6.2f}  {status:<8}  {remark:<18}") # print formatted row


def print_subject_breakdown(student):                        # define function to print per-subject grade breakdown
    print("")
    print(f"  {'Subject':<12}  {'Grade':>6}  {'Status':<8}  {'Remarks':<18}") # print breakdown header
    print("  " + "─" * 50)                                   #   print divider line
    for index in range(len(SUBJECTS)):                       #   loop through each subject
        grade = student[index + 1]                           #     get the grade for this subject
        print(f"  {SUBJECTS[index]:<12}  {grade:>6.1f}  {get_status(grade):<8}  {get_remarks(grade):<18}") # print subject row
    average = get_gpa(student)                               #   compute the overall GPA
    print("  " + "─" * 50)                                   #   print divider line
    print(f"  {'GPA':<12}  {average:>6.2f}  {get_status(average):<8}  {get_remarks(average):<18}") # print GPA row
