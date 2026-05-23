# ============================================================
#  view_student.py
#  Purpose : Handles displaying all student records in a
#            formatted table.
# ============================================================

from config  import students                                 # import shared 2D list
from display import print_section, print_table_header, print_student_row, print_divider # import display functions


def view_all_students():                                     # define function to display all student records
    print_section("All Student Records")                     #   print section title
    print("")

    if len(students) == 0:                                   #   if the 2D list is empty,
        print("  No records found.")                         #     notify the user and stop
        return

    print_table_header()                                     #   print the table column headers
    for index in range(len(students)):                       #   loop through each student in the 2D list
        print_student_row(index + 1, students[index])        #     print the student's row
    print_divider()                                          #   print bottom divider line
    print(f"  Total: {len(students)} student(s)")            #   print the total number of students
