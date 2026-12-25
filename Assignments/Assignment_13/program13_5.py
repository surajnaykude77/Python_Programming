##########################################################################
#
#   Q. Write a program which accepts marks and displays grade.
#       >= 75 : Distinction
#       >= 60 : First Class
#       >= 50 : Second Class
#       <  50 : Fail
#
##########################################################################

"""
    Input  : 78
    Output : Distinction
"""

##########################################################################
#
# Function Name  : DisplayGrade
# Input          : Float
# Output         : None
# Description    : Displays grade based on marks between 0 and 100
# Date           : 25/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayGrade(fMarks):
    if (fMarks < 0.0) or (fMarks > 100.0):
        print("Invalid marks")
    elif fMarks >= 75.0:
        print("Distinction")
    elif fMarks >= 60.0:
        print("First Class")
    elif fMarks >= 50.0:
        print("Second Class")
    else:
        print("Fail")

def main():
    fValue = 0.0

    fValue = float(input("Enter marks : "))

    DisplayGrade(fValue)

if __name__ == "__main__":
    main()