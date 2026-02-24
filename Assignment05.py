# ------------------------------------------------------------------------------------------ #
# Title: Assignment05
# Desc: This assignment demonstrates using dictionaries, files, and exception handling
# Change Log: (Who, When, What)
#   PSheehy, 2026-02-24, Created Script
# ------------------------------------------------------------------------------------------ #


# Import the additional modules
import json

# Define the Data Constants
MENU: str = """
---- Course Registration Program --------
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
-----------------------------------------
"""
# Define the Data Constants
FILE_NAME: str = "Enrollments.json"
# Set up the dict keys, to prevent mistakes in spelling
STUD_KEY_FIRST: str = "FirstName"
STUD_KEY_LAST: str = "LastName"
STUD_KEY_COURSE: str = "CourseName"

# Define the Data Variables and constants
student_first_name: str = ""  # Holds the first name of a student entered by the user.
student_last_name: str = ""  # Holds the last name of a student entered by the user.
course_name: str = ""  # Holds the name of a course entered by the user.
student_data: dict = {}  # one row of student data
students: list = []  # a table of student data
# Note: Remove csv_data later since it is NOT needed with the JSON File
csv_data: str = ""  # Holds combined CSV data.
file = None  # Holds a reference to an opened file.
menu_choice: str ="" # Hold the choice made by the user.
file_exists: bool = True # Variable flag, we assume the file exists
file_choice: str = "" # Hold the file creation choice made by the user.


# When the program starts, read the file data into a list of dicts (table)
# Make sure to check for missing file errors and other exceptions
try:
    file = open(FILE_NAME, "r")
    students = json.load(file)
except FileNotFoundError as e:
    print("Json File not found!\n")
    print("-- Technical error Message --")
    print(e, e.__doc__, type(e), sep="\n")
    file_exists = False # set the file exists flag to false
except Exception as e:
    print("There was a non-specific error!\n")
    print("-- Technical Error Message -- ")
    print(e, e.__doc__, type(e), sep='\n')
finally:
    if file is not None and file.closed == False:
        file.close() # regardless, close the file

# Present and Process the data
while (True):

    # Present the menu of choices
    print(MENU)
    menu_choice = input("What would you like to do: ")

    # Input user data, and include error handeling on the inputs
    if menu_choice == "1":  # This will not work if it is an integer!
        try:
            student_first_name = input("Enter the student's first name: ")
            if not student_first_name.isalpha():
                raise ValueError("The first name should not contain numbers.")

            student_last_name = input("Enter the student's last name: ")
            if not student_last_name.isalpha():
                raise ValueError("The last name should not contain numbers.")

            #Don't need the ValueError check for course_name
            course_name = input("Please enter the name of the course: ")

            student_data = {STUD_KEY_FIRST: student_first_name,
                            STUD_KEY_LAST: student_last_name,
                            STUD_KEY_COURSE: course_name}
            students.append(student_data)
            print("+"*50) # added surrounding symbols to help differentiate
            print(f"You have registered {student_first_name} {student_last_name} "\
                  f"for {course_name}.")
            print("+" * 50)
        except ValueError as e:
            #print(e)  # Prints the custom message,
            print("-- Technical Error Message -- ")
            print(e.__doc__)
            print(e.__str__()) # Prints the custom message again..., so I removed the 1st
        except Exception as e:
            print("There was a non-specific error!\n")
            print("-- Technical Error Message -- ")
            print(e, e.__doc__, type(e), sep='\n')
        continue

    # Present the current data
    elif menu_choice == "2":

        # Process the data to create and display a custom message
        print("="*50)
        if  students == []:
            # Check if there was a proablem loading the file, so students is empty
            print("File loading problem. Currently no students registered!")
        else:
            for student in students:
                print(f"Student {student[STUD_KEY_FIRST]} {student[STUD_KEY_LAST]} "\
                      f"is enrolled in {student[STUD_KEY_COURSE]}")
        print("="*50)
        continue

    # Save the data to a file
    elif menu_choice == "3":

        # Check if there is data to save.
        if students == []:
            print("_" * 50)
            print("No data to save.")
            print("_" * 50)
            continue
        else:
            # Check if save file exists, and if not ask about creating one
            if not file_exists:
                print("Save file doesn't exist.")
                file_choice = input("Do you want to create one y/n? ")
                if file_choice.lower() == "y":
                    print(f"Creating save data file {FILE_NAME}")
                else:
                    print("Data not saved!")
                    continue
            try:
                file = open(FILE_NAME, "w")
                # I like the look of the json file with indent 2
                json.dump(students, file, indent=2)
            except TypeError as e:
                print("Please check that the data is in a valid JSON format\n")
                print("-- Technical Error Message -- ")
                print(e, e.__doc__, type(e), sep='\n')
            except Exception as e:
                print("-- Technical Error Message -- ")
                print("Built-In Python error info: ")
                print(e, e.__doc__, type(e), sep='\n')
            finally:
                if file is not None and file.closed == False:
                    file.close()
            print("_" * 50)
            print("The following Student data was saved:")
            for student in students:
                print(f"Student {student[STUD_KEY_FIRST]} {student[STUD_KEY_LAST]} "\
                      f"is enrolled in Course {student[STUD_KEY_COURSE]}")
            print("_" * 50)
            continue

    # Stop the loop
    elif menu_choice == "4":
        break  # out of the loop
    else:
        print("Please only choose option 1, 2, 3, or 4")

print("Program Ended")
