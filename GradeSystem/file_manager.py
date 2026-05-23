# ============================================================
#  file_manager.py
#  Purpose : Handles all file operations — create, read,
#            write, and append for students.txt.
# ============================================================

import os                                                    # import os module for file path checking
from config import FILE_NAME, SUBJECTS, students             # import constants and shared 2D list


def file_exists():                                           # define function to check if the file exists
    return os.path.exists(FILE_NAME)                         #   return True if file exists, otherwise False


def create_file_if_missing():                                # define function to create the file if it does not exist
    if not file_exists():                                    #   if the file does not exist,
        file = open(FILE_NAME, "x")                          #     create a new empty file using exclusive mode
        file.close()                                         #     close the newly created file
        print(f"  Created new records file: {FILE_NAME}")    #     notify the user that the file was created


def load_records():                                          # define function to load records from the file
    if not file_exists():                                    #   if the file does not exist,
        return                                               #     stop and do nothing

    file    = open(FILE_NAME, "r")                           #   open the file in read mode
    content = file.read().strip()                            #   read all content and remove extra whitespace
    file.close()                                             #   close the file

    if content == "":                                        #   if the file is empty,
        return                                               #     stop and do nothing

    lines = content.split("\n")                              #   split content into individual lines
    for line in lines:                                       #   loop through each line
        line  = line.strip()                                 #     remove whitespace from the line
        parts = line.split("|")                              #     split the line by "|" into parts

        if len(parts) == 5:                                  #     if the line has exactly 5 parts,
            name     = parts[0].strip()                      #       get the student name
            math     = float(parts[1].strip())               #       get the math grade as a float
            english  = float(parts[2].strip())               #       get the english grade as a float
            science  = float(parts[3].strip())               #       get the science grade as a float
            filipino = float(parts[4].strip())               #       get the filipino grade as a float
            students.append([name, math, english, science, filipino]) # add the row to the 2D list


def save_records():                                          # define function to overwrite file with updated records
    file = open(FILE_NAME, "w")                              #   open the file in write mode (clears existing content)
    for student in students:                                 #   loop through each student row in the 2D list
        line = (student[0]      + " | " +                   #     format the row as a string separated by "|"
                str(student[1]) + " | " +
                str(student[2]) + " | " +
                str(student[3]) + " | " +
                str(student[4]) + "\n")
        file.write(line)                                     #     write the formatted line to the file
    file.close()                                             #   close the file after writing


def append_record(student):                                  # define function to add one new record to the file
    file = open(FILE_NAME, "a")                              #   open the file in append mode (keeps existing content)
    line = (student[0]      + " | " +                       #   format the new row as a string separated by "|"
            str(student[1]) + " | " +
            str(student[2]) + " | " +
            str(student[3]) + " | " +
            str(student[4]) + "\n")
    file.write(line)                                         #   write the new record at the end of the file
    file.close()                                             #   close the file
