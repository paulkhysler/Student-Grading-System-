# ============================================================
#  main.py
#  Purpose : Entry point of the program. Handles the main
#            menu loop and calls each feature module.
# ============================================================

from config        import students, FILE_NAME                # import shared 2D list and file name
from file_manager  import create_file_if_missing, load_records # import file setup functions
from display       import print_header                       # import header display function
from add_student   import add_student                        # import add student function
from view_student  import view_all_students                  # import view all students function
from search_student import search_student                    # import search student function
from edit_student  import edit_student                       # import edit student function
from delete_student import delete_student                    # import delete student function
from summary       import show_summary                       # import class summary function


def show_menu():                                             # define function to display the main menu
    print("")
    print("  ┌─────────────────────────┐")
    print("  │         M E N U         │")
    print("  ├─────────────────────────┤")
    print("  │  [1]  Add student       │")
    print("  │  [2]  View all records  │")
    print("  │  [3]  Search student    │")
    print("  │  [4]  Edit a record     │")
    print("  │  [5]  Delete a record   │")
    print("  │  [6]  Class summary     │")
    print("  │  [7]  Exit              │")
    print("  └─────────────────────────┘")


def run():                                                   # define the main function to run the program
    create_file_if_missing()                                 #   create the file if it does not exist using 'x' mode
    load_records()                                           #   load existing records from the file using 'r' mode
    print_header()                                           #   display the system header banner

    if len(students) > 0:                                    #   if records were loaded,
        print(f"\n  Loaded {len(students)} existing record(s) from '{FILE_NAME}'.") # show count
    else:                                                    #   otherwise,
        print("\n  No existing records. Starting fresh.")    #     notify the user

    running = True                                           #   set running flag to True to start the loop
    while running:                                           #   loop until the user chooses to exit
        show_menu()                                          #     display the menu
        choice = input("\n  Choose an option [1-7] : ").strip() # ask the user to choose an option

        if   choice == "1":  add_student()                  #     if 1, call add student function
        elif choice == "2":  view_all_students()             #     if 2, call view all students function
        elif choice == "3":  search_student()                #     if 3, call search student function
        elif choice == "4":  edit_student()                  #     if 4, call edit student function
        elif choice == "5":  delete_student()                #     if 5, call delete student function
        elif choice == "6":  show_summary()                  #     if 6, call show summary function
        elif choice == "7":                                  #     if 7,
            print("\n  Goodbye! Records are saved in '" + FILE_NAME + "'.") # say goodbye
            running = False                                  #       set running to False to exit the loop
        else:                                                #     otherwise,
            print("  [!] Invalid choice. Please enter a number from 1 to 7.") # show error message


# ── Entry Point ───────────────────────────────────────────────
run()                                                        # call the main run function to start the program
