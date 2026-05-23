# ============================================================
#  delete_student.py
#  Purpose : Handles deleting a student record from the
#            2D list and updating the file.
# ============================================================

from config       import students                            # import shared 2D list
from validation   import input_choice                        # import input choice function
from file_manager import save_records                        # import save file function
from computation  import get_gpa                             # import GPA computation function
from display      import print_section                       # import display function
from view_student import view_all_students                   # import view function to show records


def delete_student():                                        # define function to delete a student record
    print_section("Delete Student Record")                   #   print section title
    view_all_students()                                      #   display all records for reference

    if len(students) == 0:                                   #   if no records exist,
        return                                               #     stop

    print("")
    number  = input_choice("  Enter record # to delete (0 to cancel) : ",
                           range(0, len(students) + 1))      #   ask for a valid record number
    index   = number - 1                                     #   convert to 0-based index

    if index == -1:                                          #   if the user chose 0 (cancel),
        print("  Cancelled.")                                #     notify and stop
        return

    student = students[index]                                #   get the student row to be deleted
    confirm = input(f"\n  Delete '{student[0]}'? (yes/no) : ").strip().lower() # ask for confirmation

    if confirm != "yes":                                     #   if the user did not confirm,
        print("  Cancelled.")                                #     notify and stop
        return

    students.pop(index)                                      #   remove the student from the 2D list
    save_records()                                           #   overwrite the file without the deleted record

    average = get_gpa(student)                               #   get the deleted student's GPA for display
    print(f"  [✓] Deleted: {student[0]}  |  GPA was: {average:.2f}") # confirm deletion
