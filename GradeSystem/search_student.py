# ============================================================
#  search_student.py
#  Purpose : Handles searching for a student by name and
#            displaying matching results in a table.
# ============================================================

from config  import students                                 # import shared 2D list
from display import print_section, print_table_header, print_student_row, print_divider # import display functions


def search_student():                                        # define function to search for a student by name
    print_section("Search Student")                          #   print section title
    print("")

    while True:                                              #   loop until a valid keyword is entered
        keyword = input("  Enter name to search : ").strip().lower() # ask for a search keyword
        if keyword == "":                                    #     if the keyword is empty,
            print("  [!] Search keyword cannot be empty. Please retype.") # show error message
        else:                                                #     otherwise,
            break                                            #       exit the loop

    results = []                                             #   create an empty list to hold matching results
    for student in students:                                 #   loop through each student in the 2D list
        if keyword in student[0].lower():                    #     if the keyword matches the student's name,
            results.append(student)                          #       add the student to results

    print("")
    if len(results) == 0:                                    #   if no results were found,
        print(f"  No student found matching '{keyword}'.")   #     notify the user and stop
        return

    print_table_header()                                     #   print the table column headers
    for index in range(len(results)):                        #   loop through each matching result
        print_student_row(index + 1, results[index])         #     print the student's row
    print_divider()                                          #   print bottom divider line
    print(f"  {len(results)} record(s) found.")              #   print how many results were found
