##########################################################################
#
#   Q.6 Write a program which accepts one number and displays below
#       pattern.
#
##########################################################################

"""
    Input  : 5
    Output : *  *  *  *  *
             *  *  *  *
             *  *  *
             *  *
             *
"""

##########################################################################
#
# Function Name  : DisplayPattern
# Input          : Integer
# Output         : None
# Description    : Displays a decreasing right-triangle pattern of "*"
#                  symbols
# Date           : 31/12/2026
# Author         : Suraj Navanath Naykude
#
##########################################################################

def DisplayPattern(No):
    for i in range(No):
        for j in range(No - i):
            print("*", end="  ")
        print()

def main():
    Value = int(input("Enter a number: "))

    if Value < 0:
        Value = -Value
    DisplayPattern(Value)

if __name__ == "__main__":
    main()