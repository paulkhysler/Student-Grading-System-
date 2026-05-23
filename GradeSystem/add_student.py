# ============================================================
#  add_student.py
#  Purpose : Handles adding a new student record to the
#            students 2D list and saving it to the file.
# ============================================================

from config       import students, SUBJECTS                  # import shared 2D list and subjects
from validation   import input_name, input_grade             # import input helper functions
from file_manager import append_record                       # import append file function
from display      import print_section, print_subject_breakdown # import display functions


def add_student():                                           # define function to add a new student record
    print_section("Add Student Record")                      #   print section title
    print("")

    name     = input_name()                                  #   get a valid student name from the user
    print("  Enter grades per subject:")
    math     = input_grade("Math")                           #   get a valid math grade
    english  = input_grade("English")                        #   get a valid english grade
    science  = input_grade("Science")                        #   get a valid science grade
    filipino = input_grade("Filipino")                       #   get a valid filipino grade

    student = [name, math, english, science, filipino]       #   create a new row for the 2D list
    students.append(student)                                 #   add the row to the students 2D list
    append_record(student)                                   #   append the new record to the file using 'a' mode

    print("")
    print(f"  [✓] Record saved for: {name}")                 #   confirm the record was saved
    print_subject_breakdown(student)                         #   display the subject grade breakdown
