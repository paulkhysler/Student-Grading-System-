# ============================================================
#  edit_student.py
#  Purpose : Handles editing an existing student record
#            in the 2D list and updating the file.
# ============================================================

from config       import students, SUBJECTS                  # import shared 2D list and subjects
from validation   import is_valid_name, input_grade, input_choice # import validation and input functions
from file_manager import save_records                        # import save file function
from computation  import get_gpa                             # import GPA computation function
from display      import print_section, print_subject_breakdown # import display functions
from view_student import view_all_students                   # import view function to show records


def edit_student():                                          # define function to edit an existing student record
    print_section("Edit Student Record")                     #   print section title
    view_all_students()                                      #   display all records for reference

    if len(students) == 0:                                   #   if no records exist,
        return                                               #     stop

    print("")
    number = input_choice("  Enter record # to edit (0 to cancel) : ",
                          range(0, len(students) + 1))       #   ask for a valid record number
    index  = number - 1                                      #   convert to 0-based index

    if index == -1:                                          #   if the user chose 0 (cancel),
        print("  Cancelled.")                                #     notify and stop
        return

    student = students[index]                                #   get the selected student row
    print(f"\n  Editing record for: {student[0]}")           #   show which student is being edited
    print("  (Press Enter to keep the current value)\n")     #   remind user they can skip fields

    new_name = input(f"  New name [{student[0]}] : ").strip() #   ask for a new name
    if new_name == "":                                       #   if input is empty,
        pass                                                 #     keep the current name
    elif not is_valid_name(new_name):                        #   if the new name contains numbers,
        print("  [!] Invalid name. Keeping current value.")  #     show error and keep current name
    else:                                                    #   otherwise,
        students[index][0] = new_name.title()                #     update the name in the 2D list

    for index2 in range(len(SUBJECTS)):                      #   loop through each subject
        new_grade = input_grade(SUBJECTS[index2], current=str(student[index2 + 1])) # ask for a new grade
        if new_grade is not None:                            #     if a new grade was entered,
            students[index][index2 + 1] = new_grade          #       update the grade in the 2D list

    save_records()                                           #   overwrite the file with the updated 2D list

    average = get_gpa(students[index])                       #   compute the updated GPA
    print(f"\n  [✓] Record updated for: {students[index][0]}") #   confirm the update
    print_subject_breakdown(students[index])                 #   display the updated subject breakdown
