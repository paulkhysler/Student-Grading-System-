# ============================================================
#  validation.py
#  Purpose : Handles all input validation and user input
#            helper functions with error checking loops.
# ============================================================


def is_valid_name(name):                                     # define function to validate a student name
    if name.strip() == "":                                   #   if the name is empty after stripping whitespace,
        return False                                         #     return False (invalid)
    for char in name:                                        #   loop through each character in the name
        if char.isdigit():                                   #     if the character is a digit,
            return False                                     #       return False (invalid)
    return True                                              #   return True if no digits were found (valid)


def is_valid_grade(value):                                   # define function to validate a grade input
    value = value.strip()                                    #   remove whitespace from the input
    if value == "":                                          #   if the input is empty,
        return False                                         #     return False (invalid)
    for char in value:                                       #   loop through each character
        if not (char.isdigit() or char == "."):              #     if the character is not a digit or decimal point,
            return False                                     #       return False (invalid)
    grade = float(value)                                     #   convert the input to a float
    return 0 <= grade <= 100                                 #   return True if grade is between 0 and 100


def input_name(prompt="  Student name  : "):                 # define function to get a valid student name
    while True:                                              #   loop until a valid name is entered
        name = input(prompt)                                 #     ask the user to enter a name
        if name.strip() == "":                               #     if the name is empty,
            print("  [!] Name cannot be empty. Please retype.")       # show error message
        elif not is_valid_name(name):                        #     if the name contains numbers,
            print("  [!] Name must not contain numbers. Please retype.") # show error message
        else:                                                #     otherwise,
            return name.strip().title()                      #       return the name cleaned and title-cased


def input_grade(subject, current=""):                        # define function to get a valid grade for a subject
    label = f"  {subject:<10} grade (0-100)"                 #   build the input label with subject name
    if current != "":                                        #   if there is a current value (edit mode),
        label = label + f" [{current}]"                      #     show the current value in the label
    label = label + " : "                                    #   finalize the label

    while True:                                              #   loop until a valid grade is entered
        value = input(label)                                 #     ask the user to enter a grade
        if value.strip() == "" and current != "":            #     if input is empty and in edit mode,
            return None                                      #       return None to keep the current value
        if not is_valid_grade(value):                        #     if the grade is invalid,
            print("  [!] Invalid grade. Must be a number from 0 to 100.") # show error message
        else:                                                #     otherwise,
            return float(value.strip())                      #       return the grade as a float


def input_choice(prompt, valid_range):                       # define function to get a valid menu choice number
    while True:                                              #   loop until a valid number is entered
        value = input(prompt).strip()                        #     ask the user to enter a number
        if value == "":                                      #     if the input is empty,
            print("  [!] Input cannot be empty.")            #       show error message
            continue                                         #       repeat the loop
        if not value.isdigit():                              #     if the input is not a number,
            print("  [!] Please enter a valid number.")      #       show error message
            continue                                         #       repeat the loop
        number = int(value)                                  #     convert the input to an integer
        if number not in valid_range:                        #     if the number is out of the allowed range,
            print(f"  [!] Please enter a number from {valid_range[0]} to {valid_range[-1]}.") # show error
        else:                                                #     otherwise,
            return number                                    #       return the valid number
