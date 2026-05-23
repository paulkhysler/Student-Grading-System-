# ============================================================
#  config.py
#  Purpose : Stores all shared constants and the global
#            students 2D list used across all modules.
# ============================================================

FILE_NAME     = "students.txt"                               # set the file name where records are saved
PASSING_GRADE = 75                                           # set the minimum grade to pass
SUBJECTS      = ["Math", "English", "Science", "Filipino"]  # define the fixed list of subjects

# ── 2D List ───────────────────────────────────────────────────
# Structure: [ [name, math, english, science, filipino], ... ]
# Example  : [ ["Juan dela Cruz", 88.0, 90.0, 75.0, 82.0], ... ]
students = []                                                # initialize an empty 2D list for student records
